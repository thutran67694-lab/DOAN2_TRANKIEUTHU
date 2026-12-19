
# ============================================================
# DO AN 2: DU BAO KHOI LUONG PHU PHAM NONG NGHIEP
# HUAN LUYEN VA SO SANH 4 MO HINH HOC MAY
# ============================================================

import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.multioutput import MultiOutputRegressor

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ------------------------------------------------------------
# 1. TAO CAC THU MUC LUU KET QUA
# ------------------------------------------------------------

Path("results").mkdir(exist_ok=True)
Path("models").mkdir(exist_ok=True)
Path("charts").mkdir(exist_ok=True)


# ------------------------------------------------------------
# 2. DOC DU LIEU
# ------------------------------------------------------------

df = pd.read_csv("data/du_lieu_phu_pham.csv")

print("DA DOC DU LIEU THANH CONG!")
print("Kich thuoc du lieu:", df.shape)


# ------------------------------------------------------------
# 3. CHON DAU VAO VA DAU RA
# ------------------------------------------------------------

features = [
    "Xa",
    "Nam",
    "Thang",
    "Dien_tich",
    "Nang_suat",
    "Luong_mua",
    "San_luong_lua"
]

targets = ["Rom_ra", "Trau"]

X = df[features]
y = df[targets]


# ------------------------------------------------------------
# 4. CHIA DU LIEU THEO THOI GIAN
# ------------------------------------------------------------

# Du lieu nam 2021-2025 dung de huan luyen
train_mask = df["Nam"] <= 2025

# Du lieu nam 2026 dung de kiem tra
test_mask = df["Nam"] == 2026

X_train = X.loc[train_mask]
X_test = X.loc[test_mask]

y_train = y.loc[train_mask]
y_test = y.loc[test_mask]

print("\n===== CHIA DU LIEU =====")
print("So dong huan luyen:", len(X_train))
print("So dong kiem tra:", len(X_test))


# ------------------------------------------------------------
# 5. TIEN XU LY DU LIEU
# ------------------------------------------------------------

# Cot Xa la du lieu dang chu
categorical_features = ["Xa"]

# Cac cot con lai la du lieu so
numeric_features = [
    "Nam",
    "Thang",
    "Dien_tich",
    "Nang_suat",
    "Luong_mua",
    "San_luong_lua"
]

# Chuyen cot Xa thanh dang so bang One-Hot Encoding
# Chuan hoa cac cot so
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numeric",
            StandardScaler(),
            numeric_features
        )
    ]
)


# ------------------------------------------------------------
# 6. KHAI BAO 4 MO HINH HOC MAY
# ------------------------------------------------------------

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        max_depth=8,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        random_state=42
    ),

    "Gradient Boosting": MultiOutputRegressor(
        GradientBoostingRegressor(
            n_estimators=100,
            learning_rate=0.05,
            max_depth=3,
            random_state=42
        )
    )
}


# ------------------------------------------------------------
# 7. HUAN LUYEN VA DANH GIA MO HINH
# ------------------------------------------------------------

results = []
trained_models = {}

for name, model in models.items():

    print("\nDang huan luyen:", name)

    # Tao quy trinh xu ly va huan luyen
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ]
    )

    # Huan luyen
    pipeline.fit(X_train, y_train)

    # Du doan
    y_pred = pipeline.predict(X_test)

    # Tinh chi so danh gia rieng cho tung dau ra
    for i, target in enumerate(targets):

        actual = y_test[target].values
        predicted = y_pred[:, i]

        mae = mean_absolute_error(actual, predicted)

        rmse = np.sqrt(
            mean_squared_error(actual, predicted)
        )

        r2 = r2_score(actual, predicted)

        results.append({
            "Mo_hinh": name,
            "Phu_pham": target,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })

        print(
            f"{target}: "
            f"MAE={mae:.2f}, "
            f"RMSE={rmse:.2f}, "
            f"R2={r2:.4f}"
        )

    trained_models[name] = pipeline


# ------------------------------------------------------------
# 8. LUU BANG SO SANH MO HINH
# ------------------------------------------------------------

results_df = pd.DataFrame(results)

results_df.to_csv(
    "results/so_sanh_mo_hinh.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n===== BANG SO SANH MO HINH =====")
print(results_df.to_string(index=False))


# ------------------------------------------------------------
# 9. CHON MO HINH CO RMSE TRUNG BINH THAP NHAT
# ------------------------------------------------------------

average_scores = (
    results_df.groupby("Mo_hinh")["RMSE"]
    .mean()
    .sort_values()
)

best_model_name = average_scores.index[0]

best_model = trained_models[best_model_name]

print("\n===== MO HINH TOT NHAT THEO RMSE =====")
print("Ten mo hinh:", best_model_name)
print("RMSE trung binh:", round(average_scores.iloc[0], 2))


# ------------------------------------------------------------
# 10. LUU CAC MO HINH DA HUAN LUYEN
# ------------------------------------------------------------

joblib.dump(
    trained_models,
    "models/cac_mo_hinh.pkl"
)

joblib.dump(
    best_model,
    "models/mo_hinh_tot_nhat.pkl"
)


# ------------------------------------------------------------
# 11. TAO BANG DU DOAN VA SO SANH GIA TRI THUC TE
# ------------------------------------------------------------

best_predictions = best_model.predict(X_test)

prediction_df = df.loc[test_mask, ["Xa", "Nam", "Thang"]].copy()

prediction_df["Rom_ra_thuc_te"] = y_test["Rom_ra"].values
prediction_df["Rom_ra_du_doan"] = best_predictions[:, 0]

prediction_df["Trau_thuc_te"] = y_test["Trau"].values
prediction_df["Trau_du_doan"] = best_predictions[:, 1]

prediction_df.to_csv(
    "results/du_doan_kiem_tra_2026.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n===== 5 KET QUA DU DOAN DAU TIEN =====")
print(prediction_df.head().round(2).to_string(index=False))


# ------------------------------------------------------------
# 12. VE BIEU DO SO SANH CAC MO HINH
# ------------------------------------------------------------

for target in targets:

    target_data = results_df[
        results_df["Phu_pham"] == target
    ]

    plt.figure(figsize=(10, 5))

    plt.bar(
        target_data["Mo_hinh"],
        target_data["RMSE"]
    )

    plt.title(f"So sanh RMSE - {target}")
    plt.xlabel("Mo hinh hoc may")
    plt.ylabel("RMSE")
    plt.xticks(rotation=15)
    plt.tight_layout()

    plt.savefig(
        f"charts/so_sanh_RMSE_{target}.png",
        dpi=300
    )

    plt.close()


# ------------------------------------------------------------
# 13. VE BIEU DO THUC TE VA DU DOAN CUA MO HINH TOT NHAT
# ------------------------------------------------------------

for target, actual_col, pred_col in [
    ("Rom_ra", "Rom_ra_thuc_te", "Rom_ra_du_doan"),
    ("Trau", "Trau_thuc_te", "Trau_du_doan")
]:

    plt.figure(figsize=(12, 5))

    plt.plot(
        range(len(prediction_df)),
        prediction_df[actual_col],
        label="Gia tri thuc te",
        marker="o"
    )

    plt.plot(
        range(len(prediction_df)),
        prediction_df[pred_col],
        label="Gia tri du doan",
        marker="x"
    )

    plt.title(f"Thuc te va du doan - {target}")
    plt.xlabel("Thu tu mau kiem tra")
    plt.ylabel("Khoi luong (tan)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        f"charts/so_sanh_thuc_te_du_doan_{target}.png",
        dpi=300
    )

    plt.close()


# ------------------------------------------------------------
# 14. THONG BAO HOAN THANH
# ------------------------------------------------------------

print("\n======================================")
print("HUAN LUYEN MO HINH HOAN TAT!")
print("Mo hinh tot nhat:", best_model_name)
print("======================================")

print("\nCac tep da duoc luu:")
print("- results/so_sanh_mo_hinh.csv")
print("- results/du_doan_kiem_tra_2026.csv")
print("- models/cac_mo_hinh.pkl")
print("- models/mo_hinh_tot_nhat.pkl")
print("- Cac bieu do trong thu muc charts/")

