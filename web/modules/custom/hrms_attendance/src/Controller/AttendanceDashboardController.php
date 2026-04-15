<?php

namespace Drupal\hrms_attendance\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Dashboard showing today’s attendance and check‑in/out button.
 */
class AttendanceDashboardController extends ControllerBase {

  public function dashboard() {
    $uid = $this->currentUser()->id();
    // Load today’s record for this user, if any.
    $today = strtotime('today midnight');
    $tomorrow = $today + 86400;
    $ids = $this->entityTypeManager()
      ->getStorage('attendance')
      ->getQuery()
      ->condition('uid', $uid)
      ->condition('check_in', [$today, $tomorrow], 'BETWEEN')
      ->execute();
    $record = $ids ? $this->entityTypeManager()->getStorage('attendance')->load(reset($ids)) : NULL;

    return [
      '#theme' => 'attendance_dashboard',
      '#record' => $record,
      '#attached' => [
        'library' => ['hrms_attendance/hrms_attendance.common'],
      ],
    ];
  }

}
