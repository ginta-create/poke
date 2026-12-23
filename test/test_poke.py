# SPDX-FileCopyrightText: 2026 Ginta Uchiyama
# SPDX-License-Identifier: BSD-3-Clause

from poke.poke import parse_pokemon_data


def test_parse_pokemon_data_basic():
    """通常のポケモンデータが正しく整形されることを確認する."""
    dummy_data = {
        'id': 25,
        'name': 'pikachu',
        'height': 4,
        'weight': 60,
        'types': [{'type': {'name': 'electric'}}],
        'stats': [
            {'stat': {'name': 'hp'}, 'base_stat': 35},
            {'stat': {'name': 'attack'}, 'base_stat': 55},
            {'stat': {'name': 'defense'}, 'base_stat': 40},
            {'stat': {'name': 'speed'}, 'base_stat': 90},
        ],
    }
    result = parse_pokemon_data(dummy_data)
    assert 'ID: 25' in result
    assert 'Name: pikachu' in result
    assert 'Type: electric' in result
    assert 'Height: 0.4m' in result
    assert 'Weight: 6.0kg' in result
    assert 'HP: 35, ATK: 55, DEF: 40, SPD: 90' in result


def test_parse_pokemon_data_multiple_types():
    """タイプが2つあるポケモンデータが正しく整形されることを確認する."""
    dummy_data = {
        'id': 6,
        'name': 'charizard',
        'height': 17,
        'weight': 905,
        'types': [
            {'type': {'name': 'fire'}},
            {'type': {'name': 'flying'}},
        ],
        'stats': [
            {'stat': {'name': 'hp'}, 'base_stat': 78},
            {'stat': {'name': 'attack'}, 'base_stat': 84},
            {'stat': {'name': 'defense'}, 'base_stat': 78},
            {'stat': {'name': 'speed'}, 'base_stat': 100},
        ],
    }
    result = parse_pokemon_data(dummy_data)
    assert 'Type: fire, flying' in result
    assert 'Height: 1.7m' in result
    assert 'Weight: 90.5kg' in result


def test_parse_pokemon_data_missing_fields():
    """一部の項目が欠けているデータでもエラーにならず処理できることを確認する."""
    result = parse_pokemon_data({})
    assert 'ID: -1' in result
    assert 'Name: unknown' in result
    assert 'HP: ?, ATK: ?, DEF: ?, SPD: ?' in result
