<?php

namespace Drupal\hrms_process\Attendance;

/**
 * Simple wrapper that delegates to the original hrms_attendance cron implementation.
 */
class AttendanceAbsenceChecker {

  public function run(): void {
    if (function_exists('hrms_attendance_cron')) {
      hrms_attendance_cron();
    }
  }

}
