# poke

![ROS 2 CI](https://github.com/ginta-create/poke/actions/workflows/test.yml/badge.svg)

[PokéAPI](https://pokeapi.co/) から指定したポケモンの情報（ID, 名前, タイプ, 高さ, 重さ, 種族値）を取得し, ROS 2のトピックにパブリッシュするパッケージです。

同一ポケモンへの重複アクセスを減らすため, 取得したデータはノード内のメモリにキャッシュされます。
