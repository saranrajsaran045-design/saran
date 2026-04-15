<?php

namespace Drupal\hrms_process\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Simple HRMS overview page with links to each functional dashboard.
 */
class ProcessDashboardController extends ControllerBase {

  public function dashboard() {
    $links = [
      $this->link('hrms_employee.dashboard', $this->t('Employee Directory')),
      $this->link('hrms_attendance.dashboard', $this->t('Attendance Dashboard')),
      $this->link('hrms_leave.dashboard', $this->t('Leave Dashboard')),
      $this->link('hrms_payroll.dashboard', $this->t('Payroll Dashboard')),
      $this->link('hrms_performance.dashboard', $this->t('Performance Dashboard')),
    ];

    return [
      '#type' => 'markup',
      '#markup' => '<h1>' . $this->t('HRMS Overview') . '</h1><ul>' . implode('', array_map(function($l){ return '<li>' . $l . '</li>'; }, $links)) . '</ul>',
    ];
  }

  /** Helper to generate a URL link. */
  protected function link($route_name, $title) {
    $url = $this->url($route_name);
    return '<a href="' . $url . '">' . $title . '</a>';
  }

}
