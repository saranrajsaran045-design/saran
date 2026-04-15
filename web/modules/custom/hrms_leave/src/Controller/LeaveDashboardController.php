<?php

namespace Drupal\hrms_leave\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Dashboard for leave requests.
 */
class LeaveDashboardController extends ControllerBase {

  public function dashboard() {
    $leaves = $this->entityTypeManager()
      ->getStorage('leave_request')
      ->loadMultiple();

    $rows = [];
    foreach ($leaves as $l) {
      $rows[] = [
        $l->id(),
        $l->getOwnerId(),
        $l->get('type')->entity ? $l->get('type')->entity->label() : '',
        $l->get('start_date')->value,
        $l->get('end_date')->value,
        $l->get('status')->value,
      ];
    }

    return [
      '#theme' => 'leave_dashboard',
      '#leaves' => $rows,
      '#attached' => [
        'library' => ['hrms_leave/hrms_leave.common'],
      ],
    ];
  }

}
