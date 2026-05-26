Feature: Roles and Permissions

  Scenario: Create role
    Given user is logged into the application
    And user navigates to roles and permissions page
    When user creates a new role
    Then role should be created successfully


  Scenario: Search role
    Given user is logged into the application
    And user navigates to roles and permissions page
    When user searches the created role
    Then created role should appear in search result


  Scenario: Edit role
    Given user is logged into the application
    And user navigates to roles and permissions page
    When user edits the role
    Then role should be updated successfully


  Scenario: Delete role
    Given user is logged into the application
    And user navigates to roles and permissions page
    When user deletes the updated role
    Then role should be deleted successfully