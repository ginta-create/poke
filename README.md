# poke

![ROS 2 CI](https://github.com/ginta-create/poke/actions/workflows/test.yml/badge.svg)

## 概要
[PokéAPI](https://pokeapi.co/) から指定したポケモンの情報（ID, 名前, タイプ, 高さ, 重さ, 種族値）を取得し, ROS 2のトピックにパブリッシュするパッケージです。

同一ポケモンへの重複アクセスを減らすため, 取得したデータはノード内のメモリにキャッシュされます。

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

## 動作環境
- Ubuntu 24.04
- Python3
- `python3-requests`
