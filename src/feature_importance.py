import os
import json
import numpy as np

from catboost import CatBoostClassifier

def save_top_features_importance(processed_df, output_dir):
    model = CatBoostClassifier()
    model.load_model('./models/my_catboost.cbm')

    feature_names = processed_df.columns.tolist()
    top_features = dict(sorted(zip(feature_names, model.get_feature_importance()), key=lambda x: x[1], reverse=True)[:5])

    with open(os.path.join(output_dir, 'feature_importance.json'), 'w') as f:
        json.dump(top_features, f, indent=4)
