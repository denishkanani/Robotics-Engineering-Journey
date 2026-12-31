# Bayesian obstacle detection example.

prior_obstacle = 0.10
prior_clear = 1.0 - prior_obstacle

# Sensor characteristics.
p_alert_given_obstacle = 0.90
p_alert_given_clear = 0.20

# Total probability of receiving an alert.
p_alert = (
    p_alert_given_obstacle * prior_obstacle
    + p_alert_given_clear * prior_clear
)

# Posterior probability after an alert.
posterior_obstacle_given_alert = (
    p_alert_given_obstacle * prior_obstacle / p_alert
)

# Probability of no alert.
p_no_alert = 1.0 - p_alert

# Posterior probability after no alert.
posterior_obstacle_given_no_alert = (
    (1.0 - p_alert_given_obstacle) * prior_obstacle
    / p_no_alert
)

print("BAYES RULE: OBSTACLE DETECTION")
print("Prior obstacle probability:", prior_obstacle)
print("Probability of sensor alert:", p_alert)
print("Obstacle probability after alert:",
      posterior_obstacle_given_alert)
print("Obstacle probability after no alert:",
      posterior_obstacle_given_no_alert)

assert abs(p_alert - 0.27) < 1e-12
assert abs(posterior_obstacle_given_alert - 1/3) < 1e-12
assert abs(posterior_obstacle_given_no_alert - (0.01/0.73)) < 1e-12

print("All checks passed.")
