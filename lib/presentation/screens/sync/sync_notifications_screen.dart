import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:intl/intl.dart';
import 'package:vocabflip/l10n/app_localizations.dart';
import '../../../core/theme/app_colors.dart';
import '../../../data/local/daos/sync_queue_dao.dart';
import '../../../data/models/sync_queue_item.dart';
import '../../providers/deck_provider.dart';
import '../../providers/flashcard_provider.dart';
import '../../providers/sync_provider.dart';

/// Screen showing offline sync queue health, deck update notifications, and history
class SyncNotificationsScreen extends StatefulWidget {
  const SyncNotificationsScreen({super.key});

  @override
  State<SyncNotificationsScreen> createState() =>
      _SyncNotificationsScreenState();
}

class _SyncNotificationsScreenState extends State<SyncNotificationsScreen> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final syncProvider = context.read<SyncProvider>();
      syncProvider.loadNotifications();
      if (!kIsWeb) {
        syncProvider.refreshQueueHealth();
      }
    });
  }

  Future<void> _handleRefresh(SyncProvider provider) async {
    if (!kIsWeb) {
      await provider.drainPendingQueue(force: true);
      await provider.refreshQueueHealth();
    }
    await provider.checkForUpdates(drainQueue: false);
    await provider.loadNotifications();
  }

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;

    return Scaffold(
      appBar: AppBar(
        title: Text(l10n.updates),
        actions: [
          Consumer<SyncProvider>(
            builder: (context, provider, _) {
              if (provider.unreadCount > 0) {
                return TextButton(
                  onPressed: () => provider.markAllNotificationsRead(),
                  child: Text(l10n.markAllRead),
                );
              }
              return const SizedBox.shrink();
            },
          ),
        ],
      ),
      body: Consumer<SyncProvider>(
        builder: (context, provider, _) {
          if (provider.isChecking) {
            return const Center(child: CircularProgressIndicator());
          }

          final hasQueueStatus = !kIsWeb &&
              (provider.pendingQueueCount > 0 ||
                  provider.quarantinedItems.isNotEmpty ||
                  provider.lastSyncError != null ||
                  provider.isDrainingQueue);

          if (hasQueueStatus ||
              provider.availableUpdates.isNotEmpty ||
              provider.notifications.isNotEmpty) {
            return _buildContentList(
              context,
              provider,
              hasQueueStatus: hasQueueStatus,
            );
          }

          return _buildEmptyState(context);
        },
      ),
    );
  }

  Widget _buildContentList(
    BuildContext context,
    SyncProvider provider, {
    required bool hasQueueStatus,
  }) {
    final l10n = AppLocalizations.of(context)!;

    return RefreshIndicator(
      onRefresh: () => _handleRefresh(provider),
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          if (hasQueueStatus) ...[
            ..._buildQueueHealthSection(context, provider),
            if (provider.availableUpdates.isNotEmpty ||
                provider.notifications.isNotEmpty)
              const SizedBox(height: 24),
          ],

          // Available updates section
          if (provider.availableUpdates.isNotEmpty) ...[
            Text(
              l10n.availableUpdates,
              style: Theme.of(context).textTheme.titleMedium?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
            ),
            const SizedBox(height: 8),
            Text(
              l10n.decksHaveUpdates(provider.availableUpdates.length),
              style: Theme.of(context).textTheme.bodySmall?.copyWith(
                    color: AppColors.textSecondary(context),
                  ),
            ),
            const SizedBox(height: 16),

            // Sync all button
            if (provider.availableUpdates.length > 1)
              Padding(
                padding: const EdgeInsets.only(bottom: 16),
                child: OutlinedButton.icon(
                  icon: const Icon(Icons.sync),
                  label: Text(l10n.syncAll),
                  onPressed: provider.isSyncing
                      ? null
                      : () async {
                          final deckProvider = context.read<DeckProvider>();
                          final flashcardProvider =
                              context.read<FlashcardProvider>();
                          await provider.syncAll();
                          await deckProvider.loadDecks();
                          final selectedId = deckProvider.selectedDeck?.id;
                          if (selectedId != null) {
                            await deckProvider.selectDeck(selectedId);
                          }
                          final currentDeckId = flashcardProvider.currentDeckId;
                          if (currentDeckId != null) {
                            await flashcardProvider
                                .loadFlashcards(currentDeckId);
                          }
                        },
                ),
              ),

            // Update cards
            ...provider.availableUpdates.map((update) {
              final isSyncing =
                  provider.syncingDeckId == update.link.localDeckId;

              return Card(
                margin: const EdgeInsets.only(bottom: 12),
                child: ListTile(
                  leading: CircleAvatar(
                    backgroundColor: AppColors.accent.withValues(alpha: 0.1),
                    child: const Icon(Icons.sync, color: AppColors.accent),
                  ),
                  title: Text(update.publicDeck.name),
                  subtitle: Text(
                    'v${update.link.importedVersion} → v${update.publicDeck.version}',
                  ),
                  trailing: isSyncing
                      ? const SizedBox(
                          width: 20,
                          height: 20,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : ElevatedButton(
                          onPressed: () async {
                            final localDeckId = update.link.localDeckId;
                            final deckProvider = context.read<DeckProvider>();
                            final flashcardProvider =
                                context.read<FlashcardProvider>();
                            final ok = await provider.syncDeck(localDeckId);
                            if (!ok) return;
                            await deckProvider.loadDecks();
                            if (deckProvider.selectedDeck?.id == localDeckId) {
                              await deckProvider.selectDeck(localDeckId);
                            }
                            if (flashcardProvider.currentDeckId ==
                                localDeckId) {
                              await flashcardProvider
                                  .loadFlashcards(localDeckId);
                            }
                          },
                          child: Text(l10n.sync),
                        ),
                ),
              );
            }),

            if (provider.notifications.isNotEmpty) const SizedBox(height: 24),
          ],

          // Notification history
          if (provider.notifications.isNotEmpty) ...[
            Text(
              l10n.history,
              style: Theme.of(context).textTheme.titleMedium?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
            ),
            const SizedBox(height: 12),
            ..._buildNotificationItems(context, provider),
          ],
        ],
      ),
    );
  }

  List<Widget> _buildQueueHealthSection(
      BuildContext context, SyncProvider provider) {
    final l10n = AppLocalizations.of(context)!;
    final dateFormat = DateFormat.yMMMd().add_jm();

    return [
      Text(
        l10n.syncQueueTitle,
        style: Theme.of(context).textTheme.titleMedium?.copyWith(
              fontWeight: FontWeight.bold,
            ),
      ),
      const SizedBox(height: 12),
      if (provider.pendingQueueCount > 0 ||
          provider.isDrainingQueue ||
          (provider.lastSyncError != null &&
              provider.quarantinedItems.isEmpty)) ...[
        Card(
          margin: const EdgeInsets.only(bottom: 12),
          child: Padding(
            padding: const EdgeInsets.all(14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(
                      provider.isDrainingQueue
                          ? Icons.sync
                          : Icons.cloud_upload_outlined,
                      color: provider.lastSyncError != null
                          ? AppColors.warning
                          : AppColors.primary,
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        provider.isDrainingQueue
                            ? l10n.syncingChanges
                            : provider.pendingQueueCount > 0
                                ? l10n.syncPendingSummary(
                                    provider.pendingQueueCount)
                                : l10n.syncPaused,
                        style: Theme.of(context).textTheme.titleSmall?.copyWith(
                              fontWeight: FontWeight.w600,
                            ),
                      ),
                    ),
                    if (!provider.isDrainingQueue)
                      TextButton.icon(
                        onPressed: () =>
                            provider.drainPendingQueue(force: true),
                        icon: const Icon(Icons.sync, size: 16),
                        label: Text(l10n.syncNow),
                      ),
                  ],
                ),
                if (provider.lastSyncError != null) ...[
                  const SizedBox(height: 6),
                  Text(
                    l10n.syncLastErrorLabel(provider.lastSyncError!),
                    style: Theme.of(context).textTheme.bodySmall?.copyWith(
                          color: AppColors.warning,
                        ),
                  ),
                ],
              ],
            ),
          ),
        ),
      ],
      if (provider.quarantinedItems.isNotEmpty) ...[
        Text(
          l10n.syncFailedItemsTitle(provider.quarantinedItems.length),
          style: Theme.of(context).textTheme.titleSmall?.copyWith(
                fontWeight: FontWeight.bold,
                color: AppColors.error,
              ),
        ),
        const SizedBox(height: 4),
        Text(
          l10n.syncFailedItemsSubtitle,
          style: Theme.of(context).textTheme.bodySmall?.copyWith(
                color: AppColors.textSecondary(context),
              ),
        ),
        const SizedBox(height: 12),
        ...provider.quarantinedItems.map((item) {
          final payload = SyncQueueDao.decodePayload(item.payload);
          final preview = _itemPreview(item, payload);
          final errorMessage =
              SyncQueueDao.quarantineError(item) ?? l10n.syncUnknownError;
          final failedAt = SyncQueueDao.quarantineFailedAt(item);
          final retryCount = SyncQueueDao.quarantineRetryCount(item);

          return Card(
            margin: const EdgeInsets.only(bottom: 10),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
              side: BorderSide(
                color: AppColors.error.withValues(alpha: 0.25),
              ),
            ),
            child: Padding(
              padding: const EdgeInsets.all(14),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      CircleAvatar(
                        radius: 16,
                        backgroundColor:
                            AppColors.error.withValues(alpha: 0.12),
                        child: const Icon(
                          Icons.sync_problem_rounded,
                          size: 18,
                          color: AppColors.error,
                        ),
                      ),
                      const SizedBox(width: 10),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              '${_localizedEntityType(l10n, item.entityType)} · ${_localizedOperation(l10n, item.operation)}',
                              style: Theme.of(context)
                                  .textTheme
                                  .titleSmall
                                  ?.copyWith(fontWeight: FontWeight.w700),
                            ),
                            if (preview.isNotEmpty)
                              Text(
                                preview,
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: Theme.of(context)
                                    .textTheme
                                    .bodySmall
                                    ?.copyWith(
                                      color: AppColors.textSecondary(context),
                                    ),
                              ),
                          ],
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 8),
                  Text(
                    errorMessage,
                    style: Theme.of(context).textTheme.bodySmall?.copyWith(
                          color: AppColors.error,
                        ),
                  ),
                  if (failedAt != null || retryCount > 0) ...[
                    const SizedBox(height: 4),
                    Text(
                      [
                        if (failedAt != null) dateFormat.format(failedAt),
                        if (retryCount > 0) l10n.syncRetryAttempts(retryCount),
                      ].join(' · '),
                      style: Theme.of(context).textTheme.bodySmall?.copyWith(
                            color: AppColors.textSecondary(context),
                            fontSize: 11,
                          ),
                    ),
                  ],
                  const SizedBox(height: 10),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.end,
                    children: [
                      TextButton.icon(
                        onPressed: provider.isDrainingQueue
                            ? null
                            : () => provider.discardQuarantinedItem(item.id),
                        style: TextButton.styleFrom(
                          foregroundColor: AppColors.error,
                        ),
                        icon: const Icon(Icons.delete_outline, size: 18),
                        label: Text(l10n.discard),
                      ),
                      const SizedBox(width: 8),
                      OutlinedButton.icon(
                        onPressed: provider.isDrainingQueue
                            ? null
                            : () => provider.retryQuarantinedItem(item.id),
                        icon: const Icon(Icons.refresh, size: 18),
                        label: Text(l10n.retry),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          );
        }),
      ],
    ];
  }

  String _localizedEntityType(AppLocalizations l10n, String entityType) {
    switch (entityType) {
      case 'deck':
        return l10n.syncEntityDeck;
      case 'flashcard':
        return l10n.syncEntityFlashcard;
      default:
        return entityType;
    }
  }

  String _localizedOperation(AppLocalizations l10n, String operation) {
    switch (operation) {
      case 'CREATE':
        return l10n.syncOpCreate;
      case 'UPDATE':
        return l10n.syncOpUpdate;
      case 'DELETE':
        return l10n.syncOpDelete;
      default:
        return operation;
    }
  }

  String _itemPreview(SyncQueueItem item, Map<String, dynamic> payload) {
    final name = payload['name']?.toString().trim();
    if (name != null && name.isNotEmpty) return name;
    final front = payload['front']?.toString().trim();
    if (front != null && front.isNotEmpty) return front;
    return item.entityId;
  }

  List<Widget> _buildNotificationItems(
      BuildContext context, SyncProvider provider) {
    final l10n = AppLocalizations.of(context)!;

    return provider.notifications.map((notification) {
      final dateFormat = DateFormat.yMMMd().add_jm();

      final surfaceColor = Theme.of(context).colorScheme.surface;
      final cardBgColor = notification.isRead
          ? surfaceColor
          : Color.lerp(surfaceColor, AppColors.primary, 0.05)!;

      return Card(
        margin: const EdgeInsets.only(bottom: 8),
        color: cardBgColor,
        child: ListTile(
          leading: CircleAvatar(
            backgroundColor: notification.isRead
                ? Colors.grey.shade200
                : AppColors.primary.withOpacity(0.1),
            child: Icon(
              Icons.update,
              color: notification.isRead
                  ? AppColors.textSecondaryLight
                  : AppColors.primary,
            ),
          ),
          title: Text(notification.deckName),
          subtitle: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                l10n.updatedToVersion(notification.newVersion),
                style: Theme.of(context).textTheme.bodySmall,
              ),
              Text(
                dateFormat.format(notification.createdAt),
                style: Theme.of(context).textTheme.bodySmall?.copyWith(
                      color: AppColors.textSecondaryLight,
                      fontSize: 11,
                    ),
              ),
            ],
          ),
          isThreeLine: true,
          onTap: () {
            if (!notification.isRead) {
              provider.markNotificationRead(notification.id);
            }
          },
        ),
      );
    }).toList();
  }

  Widget _buildEmptyState(BuildContext context) {
    final l10n = AppLocalizations.of(context)!;

    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(
            Icons.notifications_none,
            size: 64,
            color: AppColors.textSecondaryLight,
          ),
          const SizedBox(height: 16),
          Text(
            l10n.allCaughtUp,
            style: Theme.of(context).textTheme.titleMedium,
          ),
          const SizedBox(height: 8),
          Text(
            l10n.noUpdatesAvailable,
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  color: AppColors.textSecondaryLight,
                ),
          ),
          const SizedBox(height: 24),
          OutlinedButton.icon(
            icon: const Icon(Icons.refresh),
            label: Text(l10n.checkForUpdates),
            onPressed: () => _handleRefresh(context.read<SyncProvider>()),
          ),
        ],
      ),
    );
  }
}
