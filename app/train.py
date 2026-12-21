import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

print(f"Accuracy: {model.score(X_test, y_test):.2f}")
joblib.dump(model, "models/iris.joblib")
print("Model saved to models/iris.joblib")
