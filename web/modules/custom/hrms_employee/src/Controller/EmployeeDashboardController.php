<?php

namespace Drupal\hrms_employee\Controller;

use Drupal\Core\Controller\ControllerBase;

/**
 * Provides a dashboard for employee directory.
 */
class EmployeeDashboardController extends ControllerBase {

  public function dashboard() {
    $employees = $this->entityTypeManager()
      ->getStorage('employee')
      ->loadMultiple();

    $rows = [];
    foreach ($employees as $e) {
      $rows[] = [
        $e->id(),
        $e->get('full_name')->value,
        $e->get('email')->value,
        $e->get('department')->entity ? $e->get('department')->entity->label() : '',
        $e->get('designation')->value,
      ];
    }

    return [
      '#theme' => 'employee_dashboard',
      '#employees' => $rows,
      '#attached' => [
        'library' => ['hrms_employee/hrms_employee.common'],
      ],
    ];
  }

}
