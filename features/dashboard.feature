# features/dashboard.feature

Feature: Dashboard Workflow
  As a user
  I want to test dashboard, templates and tabular view
  So that all interactions are verified

  # ── Test 1 ──────────────────────────────────────────────────────────────────
  Scenario: Dashboard map workflow
    Given user is on dashboard
    When user selects client "ramesh"
    And user clicks marker 1
    And user opens and closes asset details
    And user applies filters
    And user clicks marker 2
    And user opens and closes asset details
    And user clicks filter tab 2
    And user clicks marker 1
    And user opens and closes asset details
    And user clicks filter tab 3
    And user applies filters
    And user clicks filter tab 4
    And user applies filters
    And user clicks marker 2
    And user opens and closes asset details
    And user selects site "Phantom Health Care" from combobox
    And user clicks marker svg
    And user clicks marker svg
    And user clicks asset details button
    And user closes popup
    Then dashboard workflow is complete

  # ── Test 2 ──────────────────────────────────────────────────────────────────
  Scenario: Side button with 12H time filter
    Given user is on dashboard
    When user opens side panel and selects row 3
    And user opens template "Environment Sensor Template"
    And user clicks chart time "12H"
    And user toggles side panel
    Then side button test is complete

  # ── Test 3 ──────────────────────────────────────────────────────────────────
  Scenario: Environment sensor humidity and temperature
    Given user is on dashboard
    When user opens side panel and selects row 3
    And user opens template "Environment Sensor Template"
    And user runs parameter "Humidity" without download
    And user runs parameter "Temperature" with download
    And user runs tabular view
    Then environment sensor test is complete

  # ── Test 4 ──────────────────────────────────────────────────────────────────
  Scenario: Energy analytics all parameters
    Given user is on dashboard
    When user opens side panel and selects row 3
    And user opens template "Energy Analytics"
    And user runs all energy parameters
    And user runs tabular view
    Then energy analytics test is complete

  # ── Test 5 ──────────────────────────────────────────────────────────────────
  Scenario: MRI machine all parameters and tabular view
    Given user is on dashboard
    When user opens side panel and selects row 3
    And user opens template "MRI Machine Template"
    And user runs all MRI parameters
    And user runs tabular view
    Then MRI machine test is complete
