<?php

namespace Drupal\hrms_process\Payroll;

use Drupal\Core\Entity\EntityTypeManagerInterface;
use Psr\Log\LoggerInterface;
use Drupal\hrms_payroll\Service\PayslipGenerator;
use Symfony\Component\HttpFoundation\RequestStack;

/**
 * Generates a payroll PDF for the previous month on the first day of a month.
 */
class MonthlyPayrollGenerator {

  protected $entityTypeManager;
  protected $logger;
  protected $payslipGenerator;
  protected $requestStack;

  public function __construct(EntityTypeManagerInterface $entity_type_manager,
                              LoggerInterface $logger,
                              PayslipGenerator $payslip_generator,
                              RequestStack $request_stack) {
    $this->entityTypeManager = $entity_type_manager;
    $this->logger = $logger;
    $this->payslipGenerator = $payslip_generator;
    $this->requestStack = $request_stack;
  }

  public function run(): void {
    $today = (int) date('j');
    if ($today !== 1) {
      $this->logger->info('Not first day of month – payroll generation skipped.');
      return;
    }

    $prevMonth = date('Y-m', strtotime('first day of last month'));
    $payrollStorage = $this->entityTypeManager->getStorage('payroll');
    $ids = $payrollStorage->getQuery()
      ->condition('period', $prevMonth)
      ->execute();

    if ($ids) {
      $payroll = $payrollStorage->load(reset($ids));
      $this->logger->info('Using existing payroll run for @period.', ['@period' => $prevMonth]);
    }
    else {
      $payroll = $payrollStorage->create([
        'period' => $prevMonth,
        'status' => 'draft',
      ]);
      $payroll->save();
      $this->logger->info('Created new payroll run for @period.', ['@period' => $prevMonth]);
    }

    try {
      $file = $this->payslipGenerator->generate($payroll);
      $this->logger->info('Payroll PDF generated: @uri', ['@uri' => $file->getFileUri()]);
    }
    catch (\Exception $e) {
      $this->logger->error('Payroll PDF generation failed: @msg', ['@msg' => $e->getMessage()]);
      return;
    }

    $payroll->set('status', 'final');
    $payroll->save();
    $this->logger->info('Payroll run @pid marked final.', ['@pid' => $payroll->id()]);
  }

}
