Feature: Notification Management

  Scenario: Create a new notification rule
    Given user is logged into the application
    And user navigates to Notification Management page
    When user creates a new notification rule
    Then notification rule should be created successfully


  Scenario: Search notification rule
    Given user is logged into the application
    And user navigates to Notification Management page
    When user searches the created notification rule
    Then created notification rule should appear in search result


  Scenario: Edit notification rule
    Given user is logged into the application
    And user navigates to Notification Management page
    When user edits the notification rule
    Then notification rule should be updated successfully


  Scenario: Delete notification rule
    Given user is logged into the application
    And user navigates to Notification Management page
    When user deletes the updated notification rule
    Then notification rule should be deleted successfully