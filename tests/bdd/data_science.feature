Feature: Data science project portfolio
  As a learner showcasing data-science skills
  I want 15 projects from beginner to professional
  So that each essential topic is demonstrated

  Scenario: Portfolio spans beginner to professional
    Given the project registry
    Then it contains at least 15 projects
    And the first project is beginner level
    And the last project is professional level

  Scenario: Every project produces measurable output
    Given the project registry
    When each project runs
    Then each returns at least two metrics or tables
