Feature: Device Management

  Scenario: Create device
    Given user is logged into the application
    And user navigates to device page
    When user creates a new device
    Then device should be created successfully


  Scenario: Search device
    Given user is logged into the application
    And user navigates to device page
    When user searches the created device
    Then created device should appear in search result


  Scenario: Edit device
    Given user is logged into the application
    And user navigates to device page
    When user edits the device
    Then device should be updated successfully


  Scenario: Delete device
    Given user is logged into the application
    And user navigates to device page
    When user deletes the updated device
    Then device should be deleted successfully