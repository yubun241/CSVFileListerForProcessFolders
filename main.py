import pandas as pd
from pathlib import Path

# --- 設定項目 ---
target_root = Path("")  # スキャン対象のフォルダ
output_csv = "" # 抽出結果の保存先とファイル名のpath

def summarize_null_files():
    file_list = []

    # target_root (../null有) の下のディレクトリを走査
    if not target_root.exists():
        print(f"Error: {target_root} が見つかりません。")
        return

    # 1階層目(工程名フォルダ)を取得
    for folder in target_root.iterdir():
        if folder.is_dir():
            # その中のCSVファイルを取得
            for file in folder.glob("*.csv"):
                file_list.append({
                    "1階層目": folder.name,
                    "ファイル名": file.name
                })

    if not file_list:
        print("対象のファイルが見つかりませんでした。")
        return

    # リストをDataFrameに変換
    df_summary = pd.DataFrame(file_list)

    # CSVに保存 (日本語が含まれるため encoding='cp932' としています)
    df_summary.to_csv(output_csv, index=False, encoding='cp932')
    
    print(f"まとめ完了: {output_csv} に保存しました。")
    print(df_summary.head()) # 最初の数行を表示

if __name__ == "__main__":
    summarize_null_files()
