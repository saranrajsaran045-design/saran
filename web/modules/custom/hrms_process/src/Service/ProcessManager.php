<?php

namespace Drupal\hrms_process\Service;

/**
 * Central orchestration service.
 *
 * It simply invokes the three worker services in the required order.
 */
class ProcessManager {

  protected $attendanceChecker;
  protected $leaveNotifier;
  protected $payrollGenerator;

  public function __construct($attendance_checker,
                              $leave_notifier,
                              $payroll_generator) {
    $this->attendanceChecker = $attendance_checker;
    $this->leaveNotifier = $leave_notifier;
    $this->payrollGenerator = $payroll_generator;
  }

  /**
   * Entry point called from cron or the manual controller.
   */
  public function run(): void {
    // 1. Attendance auto‑absent.
    $this->attendanceChecker->run();

    // 2. Leave‑approval e‑mail notifications.
    $this->leaveNotifier->run();

    // 3. Monthly payroll PDF (only on the 1st).
    $this->payrollGenerator->run();
  }

}
