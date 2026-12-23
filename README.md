# poke

![ROS 2 CI](https://github.com/ginta-create/poke/actions/workflows/test.yml/badge.svg)

## 概要
[PokéAPI](https://pokeapi.co/) から指定したポケモンの情報（ID, 名前, タイプ, 高さ, 重さ, 種族値）を取得し, ROS 2のトピックにパブリッシュするパッケージです。

ポケモンデータの取得に [PokéAPI](https://pokeapi.co/) を利用しています。

## 使用準備
ライブラリをインストールしたあと、ワークスペースにリポジトリを配置してビルドします。

```bash
$ sudo apt-get update
$ sudo apt-get install -y python3-requests
$ cd ~/ros2_ws/src
$ git clone [https://github.com/](https://github.com/)<あなたのGitHub ID>/poke.git
$ cd ~/ros2_ws
$ colcon build --packages-select poke
$ source install/setup.bash
```
## 使用方法
### 1. ノードの起動

- デフォルトでは `pikachu` の情報を10秒ごとに配信します。

```bash
$ ros2 run poke poke
```

- 別のポケモンや配信間隔を指定する場合は, パラメータを渡して起動します。

```bash
$ ros2 run poke poke --ros-args -p pokemon:=charizard
```

- 図鑑番号と配信間隔を指定する例

```bash
$ ros2 run poke poke --ros-args -p pokemon:=1 -p publish_interval:=5.0
```

### 2. トピックの確認

- 別のターミナルを開き, 設定を読み込んでからトピックの内容を確認します。

```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /pokemon_info
```

- 出力例

```text
data: 'ID: 25 | Name: pikachu | Type: electric | Height: 0.4m | Weight: 6.0kg | HP: 35, ATK: 55, DEF: 40, SPD: 90'
---
```

## ノード・トピック・パラメータ

### ノード

- `poke` (`pokemon_publisher`): PokéAPIからポケモン情報を取得し, 整形してトピックにパブリッシュします。

### パブリッシュするトピック

- `/pokemon_info` (`std_msgs/msg/String`): 取得・整形したポケモン情報

### パラメータ

| パラメータ名 | 型 | デフォルト値 | 説明 |
| :--- | :--- | :--- | :--- |
| `pokemon` | `string` | `'pikachu'` | 取得対象のポケモン名（英語）または図鑑番号 |
| `publish_interval` | `double` | `10.0` | トピックを配信する間隔（秒） |

## 必要なソフトウェア
- Python3.14

## テスト環境
- Ubuntu 24.04 LTS
- Python3
- python3-requests

## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Ginta Uchiyama
- ポケモンおよび関連するデータ・名称はそれぞれの権利者に帰属します。
