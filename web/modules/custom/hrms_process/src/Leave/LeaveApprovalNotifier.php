<?php

namespace Drupal\hrms_process\Leave;

use Drupal\Core\Entity\EntityTypeManagerInterface;
use Psr\Log\LoggerInterface;

/**
 * Minimal notifier – logs approved leave requests for demonstration.
 *
 * In a real deployment you would inject \Drupal\Core\Mail\MailManagerInterface
 * and send e‑mail here.  Keeping the implementation tiny avoids accidental
 * syntax errors while still showing the intended flow.
 */
class LeaveApprovalNotifier {

  protected $entityTypeManager;
  protected $logger;

  public function __construct(EntityTypeManagerInterface $entity_type_manager,
                              LoggerInterface $logger) {
    $this->entityTypeManager = $entity_type_manager;
    $this->logger = $logger;
  }

  public function run(): void {
    $now = \Drupal::time()->getRequestTime();
    $oneDayAgo = $now - 86400;

    $storage = $this->entityTypeManager->getStorage('leave_request');
    $ids = $storage->getQuery()
      ->condition('status', 'approved')
      ->condition('changed', $oneDayAgo, '>=')
      ->condition('field_notified', 0, '=')
      ->execute();

    if (empty($ids)) {
      $this->logger->info('No newly approved leaves to notify.');
      return;
    }

    $leaves = $storage->loadMultiple($ids);
    foreach ($leaves as $leave) {
      $uid = $leave->getOwnerId();
      $this->logger->info('Would send approval e‑mail for leave @lid to uid @uid.', ['@lid' => $leave->id(), '@uid' => $uid]);
      // Mark as notified so we don't repeat.
      $leave->set('field_notified', 1);
      $leave->save();
    }
  }

}
