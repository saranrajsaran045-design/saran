<?php

namespace Drupal\hrms_process\Controller;

use Drupal\Core\Controller\ControllerBase;
use Symfony\Component\HttpFoundation\RedirectResponse;

/**
 * Allows a user with permission to run the HRMS processes on demand.
 */
class ProcessController extends ControllerBase {

  /**
   * Executes the process and redirects back with a status message.
   */
  public function run() {
    // Permission is already enforced by the route definition.
    $manager = $this->container->get('hrms_process.manager');
    $manager->run();

    $this->messenger()->addStatus($this->t('HRMS background processes have been executed.'));
    // Redirect to the HR dashboard (or any page you prefer).
    return new RedirectResponse($this->url('hrms_dashboard.dashboard'));
  }

}
