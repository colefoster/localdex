from localdex import LocalDex

def print_result(test_name, passed, details=""):
    """Print a test result with clear pass/fail indicator"""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} {test_name}")
    if details:
        print(f"   {details}")

if __name__ == "__main__":
    dex = LocalDex()
    
    print("=== Testing Basic EV Calculation Functions ===")
    
    # Test 1: Basic HP EV calculation
    print("\n1. Testing HP EV calculation:")
    test_hp = dex.get_hp_stat_from_species('Zamazenta-*', 31, 144, 100)
    print(f"   Target HP: {test_hp}")
    calculated_ev = dex.calculate_hp_ev(
        total_hp=test_hp,
        base_hp=dex.get_base_stats_from_species('Zamazenta-*').hp,
        iv=31,
        level=100
    )
    print(f"   Calculated EV: {calculated_ev}")
    passed = calculated_ev == 144
    print_result("HP EV calculation", passed, f"Expected: 144, Got: {calculated_ev}")
    
    # Test 2: Attack EV with different natures
    print("\n2. Testing Attack EV with different natures:")
    base_attack = dex.get_base_stats_from_species('Zamazenta-*').attack
    print(f"   Base Attack: {base_attack}")
    
    # Test neutral nature
    neutral_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 1.0)
    neutral_ev = dex.calculate_attack_ev(neutral_attack, base_attack, 31, 100, 1.0)
    neutral_passed = neutral_ev == 252
    print_result("Neutral nature", neutral_passed, f"Target: {neutral_attack}, EV: {neutral_ev}")
    
    # Test beneficial nature
    beneficial_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 1.1)
    beneficial_ev = dex.calculate_attack_ev(beneficial_attack, base_attack, 31, 100, 1.1)
    beneficial_passed = beneficial_ev == 252
    print_result("Beneficial nature", beneficial_passed, f"Target: {beneficial_attack}, EV: {beneficial_ev}")
    
    # Test hindering nature
    hindering_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 0.9)
    hindering_ev = dex.calculate_attack_ev(hindering_attack, base_attack, 31, 100, 0.9)
    hindering_passed = hindering_ev == 252
    print_result("Hindering nature", hindering_passed, f"Target: {hindering_attack}, EV: {hindering_ev}")
    
    print("\n=== Testing Species-Based EV Functions ===")
    
    # Test 3: Species-based EV calculations
    print("\n3. Testing species-based EV calculations:")
    test_species = "Charizard"
    target_hp = 300
    target_attack = 280
    target_speed = 299  # Changed to achievable value
    
    hp_ev = dex.calculate_hp_ev_from_species(test_species, target_hp, 31, 100)
    attack_ev = dex.calculate_attack_ev_from_species(test_species, target_attack, 31, 100, 1.1)  # Adamant
    speed_ev = dex.calculate_speed_ev_from_species(test_species, target_speed, 31, 100, 1.0)   # Neutral
    
    print(f"   {test_species} - HP: {target_hp} requires {hp_ev} EVs")
    print(f"   {test_species} - Attack: {target_attack} requires {attack_ev} EVs (Adamant)")
    print(f"   {test_species} - Speed: {target_speed} requires {speed_ev} EVs (Neutral)")
    
    # Verify the calculations
    calculated_hp = dex.get_hp_stat_from_species(test_species, 31, hp_ev, 100)
    calculated_attack = dex.get_attack_stat_from_species(test_species, 31, attack_ev, 100, 1.1)
    calculated_speed = dex.get_speed_stat_from_species(test_species, 31, speed_ev, 100, 1.0)
    
    hp_verification = calculated_hp == target_hp
    attack_verification = calculated_attack == target_attack
    speed_verification = calculated_speed == target_speed
    
    print_result("HP verification", hp_verification, f"Expected: {target_hp}, Got: {calculated_hp}")
    print_result("Attack verification", attack_verification, f"Expected: {target_attack}, Got: {calculated_attack}")
    print_result("Speed verification", speed_verification, f"Expected: {target_speed}, Got: {calculated_speed}")
    
    print("\n=== Testing EV and Nature Combination Functions ===")
    
    # Test 4: EV and nature combinations
    print("\n4. Testing EV and nature combinations:")
    
    # Test a stat that should have multiple combinations
    test_attack = 280  # Changed to achievable value
    combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, test_attack, 31, 100)
    print(f"   {test_species} Attack {test_attack} combinations: {len(combinations)}")
    for i, (ev, nature) in enumerate(combinations, 1):
        nature_name = "Hindering" if nature == 0.9 else "Neutral" if nature == 1.0 else "Beneficial"
        print(f"     {i}. EV: {ev}, Nature: {nature_name} ({nature})")
    
    combinations_passed = len(combinations) > 0
    print_result("Attack combinations", combinations_passed, f"Found {len(combinations)} combination(s)")
    
    # Test HP combinations (should always be 1)
    hp_combinations = dex.calculate_hp_ev_and_nature_combinations_from_species(test_species, target_hp, 31, 100)
    print(f"   {test_species} HP {target_hp} combinations: {len(hp_combinations)}")
    for ev, nature in hp_combinations:
        print(f"     EV: {ev}, Nature: {nature}")
    
    hp_combinations_passed = len(hp_combinations) == 1
    print_result("HP combinations", hp_combinations_passed, f"Expected: 1, Got: {len(hp_combinations)}")
    
    # Test an impossible stat
    impossible_attack = 999
    impossible_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, impossible_attack, 31, 100)
    print(f"   {test_species} Attack {impossible_attack} combinations: {len(impossible_combinations)} (should be 0)")
    
    impossible_passed = len(impossible_combinations) == 0
    print_result("Impossible stat", impossible_passed, f"Expected: 0, Got: {len(impossible_combinations)}")
    
    print("\n=== Testing Bulk EV Calculation ===")
    
    # Test 5: Bulk EV calculation
    print("\n5. Testing bulk EV calculation:")
    target_stats = {
        'hp': 300,
        'attack': 280,
        'speed': 328  # Changed to achievable value with beneficial nature (1.1)
    }
    
    ivs = {
        'hp': 31,
        'attack': 31,
        'speed': 31
    }
    
    all_evs = dex.calculate_all_evs_from_species(test_species, target_stats, ivs, 100, 1.1)
    print(f"   {test_species} bulk EV calculation:")
    for stat, ev in all_evs.items():
        print(f"     {stat}: {ev} EVs")
    
    # Verify bulk calculation
    bulk_hp = dex.get_hp_stat_from_species(test_species, ivs['hp'], all_evs['hp'], 100)
    bulk_attack = dex.get_attack_stat_from_species(test_species, ivs['attack'], all_evs['attack'], 100, 1.1)
    bulk_speed = dex.get_speed_stat_from_species(test_species, ivs['speed'], all_evs['speed'], 100, 1.1)  # Use same nature as bulk calculation
    
    bulk_hp_passed = bulk_hp == target_stats['hp']
    bulk_attack_passed = bulk_attack == target_stats['attack']
    bulk_speed_passed = bulk_speed == target_stats['speed']
    
    print_result("Bulk HP", bulk_hp_passed, f"Expected: {target_stats['hp']}, Got: {bulk_hp}")
    print_result("Bulk Attack", bulk_attack_passed, f"Expected: {target_stats['attack']}, Got: {bulk_attack}")
    print_result("Bulk Speed", bulk_speed_passed, f"Expected: {target_stats['speed']}, Got: {bulk_speed}")
    
    print("\n=== Testing Different Pokemon and Levels ===")
    
    # Test 6: Different Pokemon and levels
    print("\n6. Testing different Pokemon and levels:")
    
    test_cases = [
        ("Pikachu", 50, 150, 31),  # Level 50 Pikachu - achievable speed
        ("Blastoise", 100, 250, 31),  # Level 100 Blastoise - achievable speed
        ("Garchomp", 75, 250, 31),  # Level 75 Garchomp - achievable speed with beneficial nature
    ]
    
    for species, level, target_speed, iv in test_cases:
        speed_combinations = dex.calculate_speed_ev_and_nature_combinations_from_species(species, target_speed, iv, level)
        print(f"   {species} (Lv{level}) Speed {target_speed}: {len(speed_combinations)} combination(s)")
        for ev, nature in speed_combinations[:2]:  # Show first 2 combinations
            nature_name = "Hindering" if nature == 0.9 else "Neutral" if nature == 1.0 else "Beneficial"
            print(f"     EV: {ev}, Nature: {nature_name}")
        
        # Check if we found at least one combination
        combinations_found = len(speed_combinations) > 0
        print_result(f"{species} Lv{level} Speed {target_speed}", combinations_found, f"Found {len(speed_combinations)} combination(s)")
    
    print("\n=== Testing Edge Cases ===")
    
    # Test 7: Edge cases
    print("\n7. Testing edge cases:")
    
    # Test with different IVs
    low_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, 250, 0, 100)
    high_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, 250, 31, 100)
    print(f"   {test_species} Attack 250 with IV 0: {len(low_iv_combinations)} combinations")
    print(f"   {test_species} Attack 250 with IV 31: {len(high_iv_combinations)} combinations")
    
    low_iv_passed = len(low_iv_combinations) > 0
    high_iv_passed = len(high_iv_combinations) > 0
    print_result("Low IV combinations", low_iv_passed, f"Found {len(low_iv_combinations)} combination(s)")
    print_result("High IV combinations", high_iv_passed, f"Found {len(high_iv_combinations)} combination(s)")
    
    # Test level 1 Pokemon
    level1_combinations = dex.calculate_hp_ev_and_nature_combinations_from_species("Magikarp", 20, 31, 1)
    print(f"   Magikarp (Lv1) HP 20: {len(level1_combinations)} combination(s)")
    
    level1_passed = len(level1_combinations) == 1
    print_result("Level 1 Pokemon", level1_passed, f"Expected: 1, Got: {len(level1_combinations)}")
    
    print("\n=== Test Summary ===")
    print("All EV calculation functions have been tested!")
    print("The functions should correctly:")
    print("- Calculate EV values for given target stats")
    print("- Handle different nature modifiers")
    print("- Find all possible EV/nature combinations")
    print("- Work with species names and automatic base stat lookup")
    print("- Handle edge cases and impossible stats")
