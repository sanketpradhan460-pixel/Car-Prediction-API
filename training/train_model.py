import joblib
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from training.train_utils import DATA_FILE_PATH, MODEL_DIR, MODEL_PATH

df=(
    pd
    .read_csv(DATA_FILE_PATH)
    .drop_duplicates()
    .drop(columns=['name','model','edition'])
)

X=df.drop(columns=['selling_price'])
y=df.selling_price.copy()

x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)


num_cols=x_train.select_dtypes(include='number').columns.tolist()
cat_cols=[col for col in x_train.columns if col not in num_cols]



num_pipe=Pipeline(
    steps=[
        ('imputer',SimpleImputer(strategy='median')),
        ('scaler',StandardScaler())
    ]
)
cat_pipe=Pipeline(
    steps=[
        ('imputer',SimpleImputer(strategy='constant',fill_value='missing')),
        ('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))
    ]
)
preprocessor = ColumnTransformer(
    transformers=[
        ("num", num_pipe, num_cols),
        ("cat", cat_pipe, cat_cols),
    ]
)
rf = RandomForestRegressor(
    n_estimators=10,
    max_depth=5,
    random_state=42,
)

rf_model = Pipeline(
    steps=[
        ("preprocess", preprocessor),
        ("reg", rf),
    ]
)

rf_model.fit(x_train, y_train)
y_pred = rf_model.predict(x_test)
rmse = root_mean_squared_error(y_test, y_pred)
print(f"Test RMSE: {rmse:,.2f}")

os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump(rf_model, MODEL_PATH)
print(f"Saved model to {MODEL_PATH}")

