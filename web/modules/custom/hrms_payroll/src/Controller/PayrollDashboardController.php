<?php

namespace Drupal\hrms_payroll\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Dashboard for payroll runs.
 */
class PayrollDashboardController extends ControllerBase {

  public function dashboard() {
    $runs = $this->entityTypeManager()
      ->getStorage('payroll')
      ->loadMultiple();

    $rows = [];
    foreach ($runs as $run) {
      $rows[] = [
        $run->id(),
        $run->get('period')->value,
        $run->get('status')->value,
        $run->get('generated_at')->value,
      ];
    }

    return [
      '#theme' => 'payroll_dashboard',
      '#runs' => $rows,
      '#attached' => [
        'library' => ['hrms_payroll/hrms_payroll.common'],
      ],
    ];
  }

}
