#!/usr/bin/env python3
"""
Random Battle Sets Demo

This script demonstrates the new random battle sets functionality
in LocalDex, showing how to download and access Pokemon Showdown's
random battle data.
"""

import json
from localdex import LocalDex


def main():
    """Main demo function."""
    print("🌿 LocalDex Random Battle Sets Demo 🌿")
    print("=" * 50)
    
    # Initialize LocalDex with random battles enabled
    print("Initializing LocalDex with random battle support...")
    localdex = LocalDex(enable_random_battles=True)
    
    # Get available generations
    print("\n📊 Available Random Battle Generations:")
    generations = localdex.get_available_random_battle_generations()
    for gen in generations:
        formats = localdex.get_random_battle_formats(gen)
        print(f"  Generation {gen}: {', '.join(formats)}")
    
    # Demo 1: Get random battle sets for a specific Pokemon
    print("\n🎯 Demo 1: Getting Random Battle Sets for Venusaur")
    print("-" * 50)
    
    # Gen 9 sets
    venusaur_gen9 = localdex.get_random_battle_sets("venusaur", generation=9)
    if venusaur_gen9:
        print(f"Venusaur Gen 9 Level: {venusaur_gen9.get('level', 'N/A')}")
        print("Sets:")
        for i, set_data in enumerate(venusaur_gen9.get('sets', []), 1):
            print(f"  {i}. {set_data.get('role', 'Unknown Role')}")
            print(f"     Moves: {', '.join(set_data.get('movepool', []))}")
            print(f"     Abilities: {', '.join(set_data.get('abilities', []))}")
            print(f"     Tera Types: {', '.join(set_data.get('teraTypes', []))}")
            print()
    
    # Gen 8 data
    venusaur_gen8 = localdex.get_random_battle_sets("venusaur", generation=8)
    if venusaur_gen8:
        print(f"Venusaur Gen 8 Level: {venusaur_gen8.get('level', 'N/A')}")
        print(f"Moves: {', '.join(venusaur_gen8.get('moves', []))}")
        if 'doublesMoves' in venusaur_gen8:
            print(f"Doubles Moves: {', '.join(venusaur_gen8.get('doublesMoves', []))}")
        print()
    
    # Demo 2: Search Pokemon by move
    print("🔍 Demo 2: Searching Pokemon by Move")
    print("-" * 50)
    
    # Search for Pokemon with Giga Drain in Gen 9
    giga_drain_users = localdex.search_random_battle_pokemon_by_move("Giga Drain", generation=9)
    print(f"Pokemon with Giga Drain in Gen 9 ({len(giga_drain_users)} found):")
    for pokemon in giga_drain_users[:10]:  # Show first 10
        print(f"  - {pokemon}")
    if len(giga_drain_users) > 10:
        print(f"  ... and {len(giga_drain_users) - 10} more")
    print()
    
    # Search for Pokemon with Earthquake in Gen 8
    earthquake_users = localdex.search_random_battle_pokemon_by_move("earthquake", generation=8)
    print(f"Pokemon with Earthquake in Gen 8 ({len(earthquake_users)} found):")
    for pokemon in earthquake_users[:10]:  # Show first 10
        print(f"  - {pokemon}")
    if len(earthquake_users) > 10:
        print(f"  ... and {len(earthquake_users) - 10} more")
    print()
    
    # Demo 3: Search Pokemon by ability
    print("⚡ Demo 3: Searching Pokemon by Ability")
    print("-" * 50)
    
    # Search for Pokemon with Chlorophyll in Gen 9
    chlorophyll_users = localdex.search_random_battle_pokemon_by_ability("Chlorophyll", generation=9)
    print(f"Pokemon with Chlorophyll in Gen 9 ({len(chlorophyll_users)} found):")
    for pokemon in chlorophyll_users:
        print(f"  - {pokemon}")
    print()
    
    # Demo 4: Get all random battle sets for a generation
    print("📋 Demo 4: Getting All Random Battle Sets (Sample)")
    print("-" * 50)
    
    # Get a sample of Gen 9 sets
    all_gen9_sets = localdex.get_all_random_battle_sets(generation=9)
    print(f"Total Pokemon in Gen 9 Random Battles: {len(all_gen9_sets)}")
    
    # Show a few examples
    sample_pokemon = list(all_gen9_sets.keys())[:5]
    for pokemon_name in sample_pokemon:
        pokemon_data = all_gen9_sets[pokemon_name]
        print(f"\n{pokemon_name.title()}:")
        print(f"  Level: {pokemon_data.get('level', 'N/A')}")
        if 'sets' in pokemon_data:
            print(f"  Number of sets: {len(pokemon_data['sets'])}")
            for set_data in pokemon_data['sets']:
                print(f"    - {set_data.get('role', 'Unknown Role')}")
    
    # Demo 5: Compare different Pokemon
    print("\n🔄 Demo 5: Comparing Different Pokemon")
    print("-" * 50)
    
    pokemon_to_compare = ["charizard", "blastoise", "pikachu"]
    
    for pokemon_name in pokemon_to_compare:
        gen9_data = localdex.get_random_battle_sets(pokemon_name, generation=9)
        if gen9_data:
            print(f"\n{pokemon_name.title()} (Gen 9):")
            print(f"  Level: {gen9_data.get('level', 'N/A')}")
            if 'sets' in gen9_data:
                roles = [set_data.get('role', 'Unknown') for set_data in gen9_data['sets']]
                print(f"  Roles: {', '.join(roles)}")
    
    # Demo 6: Cache statistics
    print("\n📈 Demo 6: Cache Statistics")
    print("-" * 50)
    
    cache_stats = localdex.get_cache_stats()
    print("LocalDex Cache Statistics:")
    for key, value in cache_stats.items():
        print(f"  {key}: {value}")
    
    # Demo 7: Cleanup options
    print("\n🧹 Demo 7: Cleanup Options")
    print("-" * 50)
    print("Available cleanup methods:")
    print("  - localdex.clear_cache() - Clear LocalDex cache")
    print("  - localdex.clear_random_battle_cache() - Clear random battle cache")
    print("  - localdex.cleanup_random_battle_downloads() - Remove downloaded data")
    
    # Show how to disable random battles
    print("\n⚙️ Demo 8: Disabling Random Battles")
    print("-" * 50)
    print("To disable random battles (save memory):")
    print("  localdex = LocalDex(enable_random_battles=False)")
    
    print("\n✅ Demo completed successfully!")
    print("\nFor more information, check the documentation and test files.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        print("Make sure you have an internet connection to download the data.") 