import numpy as np

actual = np.array([1.0, 3.0, 5.0, 7.0])
predicted = np.array([1.2, 2.8, 5.4, 6.6])

errors = actual - predicted
squared_errors = errors ** 2
mse = np.mean(squared_errors)
rmse = np.sqrt(mse)
mae = np.mean(np.abs(errors))

print("OPTIMIZATION COST FUNCTION")
print("Actual:", actual)
print("Predicted:", predicted)
print("Errors:", errors)
print("Squared errors:", squared_errors)
print("MSE:", mse)
print("RMSE:", rmse)
print("MAE:", mae)

assert np.allclose(errors, [-0.2, 0.2, -0.4, 0.4])
assert np.isclose(mse, 0.1)
assert np.isclose(rmse, np.sqrt(0.1))
assert np.isclose(mae, 0.3)

print("All checks passed.")
