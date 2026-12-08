# test-dependency

Dependabot の動作確認用リポジトリ。
わざと脆弱性のある古いバージョンのライブラリを指定している。**本番では使わないこと。**

- `app/requirements.txt` : Web アプリ想定（Django など）
- `dags/requirements.txt` : Airflow DAG 想定（monorepo の `directories` 指定を試す用）
- `.github/dependabot.yml` : Dependabot の設定
