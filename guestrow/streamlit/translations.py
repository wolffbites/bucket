import json
import pandas as pd
from collections import Counter


def extract_values(data, keys):
    extracted_values = []

    if isinstance(data, dict):
        for key, value in data.items():
            if key in keys:
                extracted_values.append(value)
            extracted_values.extend(extract_values(value, keys))

    elif isinstance(data, list):
        for item in data:
            extracted_values.extend(extract_values(item, keys))

    return extracted_values

def create_translation_keys_df(path):
    with open(path, "r", encoding="utf-8") as f: # nicht dynamisch überprüfen
        data = json.load(f)
        df = pd.DataFrame(data)
        grouped_df = df.groupby(['TranslationId', 'LanguageIsoCode'])['Translation'].first().unstack()
        grouped_df.reset_index(inplace=True)
        grouped_df.fillna(0, inplace=True)

    return grouped_df

def get_used_translation_keys_from_config(path, trans_keys_config):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
        gold = extract_values(data, trans_keys_config) #trans_keys_config als argument übergeben?
        df = pd.DataFrame(Counter(gold).items())
        df.rename(columns={0:"TranslationId", 1:"Count_Config"}, inplace=True)
        df["TranslationId"] = df["TranslationId"].replace({"": 0})

    return df

def merge_dfs_trans(paths, trans_keys_config):
    dfs_dict = {}

    for key in paths:
        dfs_list_temp = []
        dfs_list_temp.append(create_translation_keys_df(f"{paths[key]['trans_keys']}"))
        dfs_list_temp.append(get_used_translation_keys_from_config(f"{paths[key]['trans_config']}", trans_keys_config))
        df_merged = pd.merge(dfs_list_temp[0], dfs_list_temp[1], how="outer")
        df_merged.fillna(0, inplace=True)
        df_merged["Count_Config"] = df_merged["Count_Config"].astype(int)
        dfs_dict[key] = df_merged

    return dfs_dict