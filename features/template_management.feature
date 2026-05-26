Feature: Template Management

  Scenario: Create template
    Given user is logged into the application
    And user navigates to template management page
    When user creates a new template
    Then template should be created successfully


  Scenario: Edit template
    Given user is logged into the application
    And user navigates to template management page
    When user edits the template
    Then template should be updated successfully


  Scenario: Delete template
    Given user is logged into the application
    And user navigates to template management page
    When user deletes the updated template
    Then template should be deleted successfully