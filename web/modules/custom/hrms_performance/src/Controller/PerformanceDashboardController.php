<?php

namespace Drupal\hrms_performance\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Dashboard for performance KPI tracking.
 */
class PerformanceDashboardController extends ControllerBase {

  public function dashboard() {
    $entities = $this->entityTypeManager()
      ->getStorage('performance')
      ->loadMultiple();

    $rows = [];
    foreach ($entities as $e) {
      $rows[] = [
        $e->id(),
        $e->get('kpi')->entity ? $e->get('kpi')->entity->label() : '',
        $e->get('rating')->value,
        $e->get('review_period')->value,
        $e->get('comments')->value,
      ];
    }

    return [
      '#theme' => 'performance_dashboard',
      '#kpis' => $rows,
      '#attached' => [
        'library' => ['hrms_performance/hrms_performance.common'],
      ],
    ];
  }

}
