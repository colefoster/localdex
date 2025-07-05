#!/usr/bin/env python3
"""
Simple test script to demonstrate LocalDex functionality.

This script shows basic usage of the LocalDex package with sample data.
"""

from localdex import LocalDex
from localdex.exceptions import PokemonNotFoundError, MoveNotFoundError

def main():
    """Demonstrate LocalDex functionality."""
    print("LocalDex Demo")
    print("=" * 50)
    
    # Initialize LocalDex
    print("Initializing LocalDex...")
    dex = LocalDex()
    
    # Test Pokemon lookup
    print("\n1. Pokemon Lookup")
    print("-" * 20)
    
    try:
        # Get Pokemon by name
        pikachu = dex.get_pokemon("pikachu")
        print(f"Pokemon: {pikachu.name} (#{pikachu.id})")
        print(f"Types: {' / '.join(pikachu.types)}")
        print(f"Base Stats: HP={pikachu.base_stats.hp}, ATK={pikachu.base_stats.attack}, DEF={pikachu.base_stats.defense}")
        print(f"Speed: {pikachu.base_stats.speed}")
        print(f"Height: {pikachu.height}m, Weight: {pikachu.weight}kg")
        print(f"Generation: {pikachu.generation}")
        print(f"Description: {pikachu.description}")
        
        # Get Pokemon by ID
        pikachu_by_id = dex.get_pokemon_by_id(25)
        print(f"\nSame Pokemon by ID: {pikachu_by_id.name}")
        
    except PokemonNotFoundError as e:
        print(f"Error: {e}")
    
    # Test move lookup
    print("\n2. Move Lookup")
    print("-" * 20)
    
    try:
        thunderbolt = dex.get_move("thunderbolt")
        print(f"Move: {thunderbolt.name}")
        print(f"Type: {thunderbolt.type}")
        print(f"Category: {thunderbolt.category}")
        print(f"Power: {thunderbolt.base_power}")
        print(f"Accuracy: {thunderbolt.accuracy}")
        print(f"PP: {thunderbolt.pp}")
        print(f"Description: {thunderbolt.description}")
        
        # Test move properties
        print(f"Is Physical: {thunderbolt.is_physical}")
        print(f"Is Special: {thunderbolt.is_special}")
        print(f"Is Status: {thunderbolt.is_status}")
        print(f"Always Hits: {thunderbolt.always_hits}")
        
    except MoveNotFoundError as e:
        print(f"Error: {e}")
    
    # Test ability lookup
    print("\n3. Ability Lookup")
    print("-" * 20)
    
    try:
        static = dex.get_ability("static")
        print(f"Ability: {static.name}")
        print(f"Description: {static.description}")
        print(f"Short Description: {static.short_description}")
        print(f"Rating: {static.rating}")
        print(f"Generation: {static.generation}")
        
        # Test ability properties
        print(f"Has Description: {static.has_description}")
        print(f"Is Competitive: {static.is_competitive}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Test item lookup
    print("\n4. Item Lookup")
    print("-" * 20)
    
    try:
        thunder_stone = dex.get_item("thunder-stone")
        print(f"Item: {thunder_stone.name}")
        print(f"Description: {thunder_stone.description}")
        print(f"Short Description: {thunder_stone.short_description}")
        print(f"Generation: {thunder_stone.generation}")
        print(f"Category: {thunder_stone.category}")
        
        # Test item properties
        print(f"Has Fling Effect: {thunder_stone.has_fling_effect}")
        if thunder_stone.has_fling_effect:
            print(f"Fling Power: {thunder_stone.fling_power}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Test search functionality
    print("\n5. Search Functionality")
    print("-" * 20)
    
    try:
        # Search for electric type Pokemon
        electric_pokemon = dex.search_pokemon(type="electric")
        print(f"Electric type Pokemon found: {len(electric_pokemon)}")
        for pokemon in electric_pokemon:
            print(f"  - {pokemon.name} (#{pokemon.id})")
        
        # Search for generation 1 Pokemon
        gen1_pokemon = dex.search_pokemon(generation=1)
        print(f"\nGeneration 1 Pokemon found: {len(gen1_pokemon)}")
        for pokemon in gen1_pokemon[:5]:  # Show first 5
            print(f"  - {pokemon.name} (#{pokemon.id})")
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Test Pokemon properties
    print("\n6. Pokemon Properties")
    print("-" * 20)
    
    try:
        pikachu = dex.get_pokemon("pikachu")
        print(f"Pokemon: {pikachu.name}")
        print(f"Primary Type: {pikachu.primary_type}")
        print(f"Secondary Type: {pikachu.secondary_type}")
        print(f"Is Dual Type: {pikachu.is_dual_type}")
        print(f"Best Attack Stat: {pikachu.best_attack_stat}")
        print(f"Best Defense Stat: {pikachu.best_defense_stat}")
        print(f"Is Physical Attacker: {pikachu.is_physical_attacker}")
        print(f"Is Special Attacker: {pikachu.is_special_attacker}")
        print(f"Is Mixed Attacker: {pikachu.is_mixed_attacker}")
        
        # Test ability access
        static_ability = pikachu.get_ability("0")
        if static_ability:
            print(f"First Ability: {static_ability.name}")
        
        # Test move access
        electric_moves = pikachu.get_moves_by_type("electric")
        print(f"Electric moves: {[move.name for move in electric_moves]}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    # Test cache statistics
    print("\n7. Cache Statistics")
    print("-" * 20)
    
    cache_stats = dex.get_cache_stats()
    for key, value in cache_stats.items():
        print(f"{key}: {value}")
    
    # Test data statistics
    print("\n8. Data Statistics")
    print("-" * 20)
    
    data_stats = dex.data_loader.get_data_stats()
    for key, value in data_stats.items():
        print(f"{key}: {value}")
    
    print("\nDemo completed successfully!")

if __name__ == "__main__":
    main() 