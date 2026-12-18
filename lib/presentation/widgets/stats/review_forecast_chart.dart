import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:vocabflip/l10n/app_localizations.dart';

import '../../../core/theme/app_colors.dart';
import '../../../data/repositories/study_analytics_repository.dart';

class ReviewForecastChart extends StatefulWidget {
  final StudyAnalyticsRepository? repository;
  final ReviewForecast? forecast;
  final String? deckId;
  final int days;

  const ReviewForecastChart({
    super.key,
    this.repository,
    this.forecast,
    this.deckId,
    this.days = 7,
  });

  @override
  State<ReviewForecastChart> createState() => _ReviewForecastChartState();
}

class _ReviewForecastChartState extends State<ReviewForecastChart> {
  Future<ReviewForecast>? _forecastFuture;

  @override
  void initState() {
    super.initState();
    _loadForecast();
  }

  @override
  void didUpdateWidget(covariant ReviewForecastChart oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (widget.forecast != oldWidget.forecast ||
        widget.deckId != oldWidget.deckId ||
        widget.days != oldWidget.days ||
        widget.repository != oldWidget.repository) {
      _loadForecast();
    }
  }

  void _loadForecast() {
    if (widget.forecast != null) {
      _forecastFuture = null;
      return;
    }
    final repo = widget.repository ?? StudyAnalyticsRepository();
    _forecastFuture = repo.getUpcomingReviewForecast(
      days: widget.days,
      deckId: widget.deckId,
    );
  }

  @override
  Widget build(BuildContext context) {
    if (widget.forecast != null) {
      return _buildChartSection(context, widget.forecast!);
    }

    return FutureBuilder<ReviewForecast>(
      future: _forecastFuture,
      builder: (context, snapshot) {
        final forecast =
            snapshot.data ?? ReviewForecast.empty(days: widget.days);
        return _buildChartSection(context, forecast);
      },
    );
  }

  Widget _buildChartSection(BuildContext context, ReviewForecast forecast) {
    final l10n = AppLocalizations.of(context)!;
    final theme = Theme.of(context);
    final isDark = theme.brightness == Brightness.dark;
    final entries = forecast.dailyCounts.entries.toList();
    final maxCount = entries.fold<int>(
      0,
      (max, entry) => entry.value > max ? entry.value : max,
    );
    final maxY = maxCount <= 0 ? 5.0 : (maxCount * 1.25).ceilToDouble();

    final overdueFg =
        isDark ? const Color(0xFFFCA5A5) : const Color(0xFFB91C1C);
    final overdueBg = AppColors.error.withValues(alpha: isDark ? 0.20 : 0.10);
    final overdueBorder =
        AppColors.error.withValues(alpha: isDark ? 0.45 : 0.30);

    final neutralFg = AppColors.textSecondary(context);
    final neutralBg = theme.colorScheme.onSurface.withValues(
      alpha: isDark ? 0.10 : 0.06,
    );
    final neutralBorder = theme.colorScheme.onSurface.withValues(
      alpha: isDark ? 0.22 : 0.14,
    );

    final newFg = isDark ? const Color(0xFF93C5FD) : const Color(0xFF1D4ED8);
    final newBg = AppColors.info.withValues(alpha: isDark ? 0.20 : 0.10);
    final newBorder = AppColors.info.withValues(alpha: isDark ? 0.45 : 0.30);

    final hasOverdue = forecast.overdueCount > 0;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          l10n.reviewForecastTitle,
          style: theme.textTheme.titleLarge?.copyWith(
            fontWeight: FontWeight.w900,
          ),
        ),
        const SizedBox(height: 10),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            _ForecastChip(
              icon: Icons.schedule,
              label: l10n.overdueCountLabel(forecast.overdueCount),
              foregroundColor: hasOverdue ? overdueFg : neutralFg,
              backgroundColor: hasOverdue ? overdueBg : neutralBg,
              borderColor: hasOverdue ? overdueBorder : neutralBorder,
            ),
            _ForecastChip(
              icon: Icons.fiber_new_rounded,
              label: l10n.unscheduledCountLabel(forecast.unscheduledCount),
              foregroundColor: newFg,
              backgroundColor: newBg,
              borderColor: newBorder,
            ),
          ],
        ),
        const SizedBox(height: 12),
        Container(
          height: 220,
          padding: const EdgeInsets.fromLTRB(16, 18, 16, 12),
          decoration: BoxDecoration(
            color: theme.colorScheme.surface,
            borderRadius: BorderRadius.circular(18),
            border: Border.all(
              color: AppColors.primary.withValues(alpha: isDark ? 0.26 : 0.14),
            ),
            boxShadow: [
              BoxShadow(
                color: Colors.black.withValues(alpha: 0.04),
                blurRadius: 16,
                offset: const Offset(0, 8),
              ),
            ],
          ),
          child: BarChart(
            BarChartData(
              alignment: BarChartAlignment.spaceAround,
              maxY: maxY,
              barTouchData: BarTouchData(
                enabled: true,
                touchTooltipData: BarTouchTooltipData(
                  getTooltipItem: (group, groupIndex, rod, rodIndex) {
                    if (groupIndex < 0 || groupIndex >= entries.length) {
                      return null;
                    }
                    final entry = entries[groupIndex];
                    final day = _dayLabel(l10n, entry.key.weekday);
                    return BarTooltipItem(
                      '$day (${entry.key.day}/${entry.key.month})\n${entry.value}',
                      const TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.w700,
                        fontSize: 12,
                      ),
                    );
                  },
                ),
              ),
              titlesData: FlTitlesData(
                show: true,
                topTitles: AxisTitles(
                  sideTitles: SideTitles(
                    showTitles: true,
                    reservedSize: 22,
                    getTitlesWidget: (value, meta) {
                      final index = value.toInt();
                      if (index < 0 || index >= entries.length) {
                        return const SizedBox.shrink();
                      }
                      final count = entries[index].value;
                      return Padding(
                        padding: const EdgeInsets.only(bottom: 4),
                        child: Text(
                          '$count',
                          style: TextStyle(
                            fontSize: 11,
                            fontWeight: count > 0
                                ? FontWeight.w700
                                : FontWeight.w500,
                            color: count > 0
                                ? AppColors.textPrimary(context)
                                : AppColors.textSecondary(context),
                          ),
                        ),
                      );
                    },
                  ),
                ),
                bottomTitles: AxisTitles(
                  sideTitles: SideTitles(
                    showTitles: true,
                    reservedSize: 28,
                    getTitlesWidget: (value, meta) {
                      final index = value.toInt();
                      if (index < 0 || index >= entries.length) {
                        return const SizedBox.shrink();
                      }
                      final isToday = index == 0;
                      return Padding(
                        padding: const EdgeInsets.only(top: 6),
                        child: Text(
                          _dayLabel(l10n, entries[index].key.weekday),
                          style: TextStyle(
                            fontSize: 12,
                            fontWeight: isToday
                                ? FontWeight.w800
                                : FontWeight.w500,
                            color: isToday
                                ? (isDark
                                    ? AppColors.secondaryLight
                                    : AppColors.secondaryDark)
                                : AppColors.textSecondary(context),
                          ),
                        ),
                      );
                    },
                  ),
                ),
                leftTitles: const AxisTitles(
                  sideTitles: SideTitles(showTitles: false),
                ),
                rightTitles: const AxisTitles(
                  sideTitles: SideTitles(showTitles: false),
                ),
              ),
              borderData: FlBorderData(show: false),
              gridData: FlGridData(
                drawVerticalLine: false,
                getDrawingHorizontalLine: (_) => FlLine(
                  color: theme.colorScheme.onSurface.withValues(alpha: 0.10),
                  strokeWidth: 1,
                ),
              ),
              barGroups: List.generate(entries.length, (index) {
                final count = entries[index].value;
                final isToday = index == 0;
                final baseColor = isToday
                    ? AppColors.secondary
                    : AppColors.primary;
                final barColor = count == 0
                    ? baseColor.withValues(alpha: isDark ? 0.28 : 0.18)
                    : baseColor;

                return BarChartGroupData(
                  x: index,
                  barRods: [
                    BarChartRodData(
                      toY: count.toDouble(),
                      color: barColor,
                      width: 22,
                      borderRadius: const BorderRadius.only(
                        topLeft: Radius.circular(6),
                        topRight: Radius.circular(6),
                      ),
                    ),
                  ],
                );
              }),
            ),
          ),
        ),
      ],
    );
  }

  String _dayLabel(AppLocalizations l10n, int weekday) {
    switch (weekday) {
      case DateTime.monday:
        return l10n.mon;
      case DateTime.tuesday:
        return l10n.tue;
      case DateTime.wednesday:
        return l10n.wed;
      case DateTime.thursday:
        return l10n.thu;
      case DateTime.friday:
        return l10n.fri;
      case DateTime.saturday:
        return l10n.sat;
      case DateTime.sunday:
      default:
        return l10n.sun;
    }
  }
}

class _ForecastChip extends StatelessWidget {
  final IconData icon;
  final String label;
  final Color foregroundColor;
  final Color backgroundColor;
  final Color borderColor;

  const _ForecastChip({
    required this.icon,
    required this.label,
    required this.foregroundColor,
    required this.backgroundColor,
    required this.borderColor,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      decoration: BoxDecoration(
        color: backgroundColor,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: borderColor),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 15, color: foregroundColor),
          const SizedBox(width: 6),
          Text(
            label,
            style: TextStyle(
              fontSize: 12,
              fontWeight: FontWeight.w700,
              color: foregroundColor,
            ),
          ),
        ],
      ),
    );
  }
}
