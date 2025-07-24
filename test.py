from localdex import LocalDex

def print_result(test_name, passed, details=""):
    """Print a test result with clear pass/fail indicator"""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} {test_name}")
    if details:
        print(f"   {details}")

if __name__ == "__main__":
    dex = LocalDex()
    
    print("=== Testing Comfey EV Calculations ===")
    
    # Test parameters
    species = "Comfey"
    level = 85
    iv = 31  # Max IVs
    target_stats = {
        'defense': 202,
        'spa': 188,  # Special Attack
        'spd': 236,  # Special Defense
        'spe': 219   # Speed
    }
    
    # Attack stat testing with minimal IVs and EVs
    attack_iv = 0  # Minimal IVs
    attack_ev = 0  # Minimal EVs
    target_attack = 93
    
    print(f"\nTesting {species} at Level {level} with max IVs:")
    print(f"Target stats: Defense={target_stats['defense']}, SpA={target_stats['spa']}, SpD={target_stats['spd']}, Spe={target_stats['spe']}")
    print(f"Attack target: {target_attack} (with minimal IVs and EVs)")
    
    # Get base stats for reference
    base_stats = dex.get_base_stats_from_species(species)
    print(f"\nBase stats: HP={base_stats.hp}, Atk={base_stats.attack}, Def={base_stats.defense}, SpA={base_stats.special_attack}, SpD={base_stats.special_defense}, Spe={base_stats.speed}")
    
    # Test 1: Calculate EVs for each stat individually
    print("\n1. Testing individual EV calculations:")
    
    # Defense EV calculation
    defense_ev = dex.calculate_defense_ev_from_species(species, target_stats['defense'], iv, level)
    print(f"   Defense {target_stats['defense']} requires {defense_ev} EVs")
    
    # Special Attack EV calculation
    spa_ev = dex.calculate_special_attack_ev_from_species(species, target_stats['spa'], iv, level)
    print(f"   Special Attack {target_stats['spa']} requires {spa_ev} EVs")
    
    # Special Defense EV calculation
    spd_ev = dex.calculate_special_defense_ev_from_species(species, target_stats['spd'], iv, level)
    print(f"   Special Defense {target_stats['spd']} requires {spd_ev} EVs")
    
    # Speed EV calculation
    speed_ev = dex.calculate_speed_ev_from_species(species, target_stats['spe'], iv, level)
    print(f"   Speed {target_stats['spe']} requires {speed_ev} EVs")
    
    # Attack stat calculation (minimal IVs and EVs)
    print(f"   Attack {target_attack} with IV={attack_iv}, EV={attack_ev}")
    calculated_attack = dex.get_attack_stat_from_species(species, attack_iv, attack_ev, level)
    print(f"   Calculated Attack: {calculated_attack}")
    
    # Test 2: Verify the calculations
    print("\n2. Verifying calculations:")
    
    calculated_defense = dex.get_defense_stat_from_species(species, iv, defense_ev, level)
    calculated_spa = dex.get_special_attack_stat_from_species(species, iv, spa_ev, level)
    calculated_spd = dex.get_special_defense_stat_from_species(species, iv, spd_ev, level)
    calculated_speed = dex.get_speed_stat_from_species(species, iv, speed_ev, level)
    
    defense_passed = calculated_defense == target_stats['defense']
    spa_passed = calculated_spa == target_stats['spa']
    spd_passed = calculated_spd == target_stats['spd']
    speed_passed = calculated_speed == target_stats['spe']
    attack_passed = calculated_attack == target_attack
    
    print_result("Defense verification", defense_passed, f"Expected: {target_stats['defense']}, Got: {calculated_defense}")
    print_result("Special Attack verification", spa_passed, f"Expected: {target_stats['spa']}, Got: {calculated_spa}")
    print_result("Special Defense verification", spd_passed, f"Expected: {target_stats['spd']}, Got: {calculated_spd}")
    print_result("Speed verification", speed_passed, f"Expected: {target_stats['spe']}, Got: {calculated_speed}")
    print_result("Attack verification", attack_passed, f"Expected: {target_attack}, Got: {calculated_attack}")
    
    # Test 3: Test EV and nature combinations
    print("\n3. Testing EV and nature combinations:")
    
    # Test each stat for possible nature combinations
    for stat_name, target_value in target_stats.items():
        if stat_name == 'defense':
            combinations = dex.calculate_defense_ev_and_nature_combinations_from_species(species, target_value, iv, level)
        elif stat_name == 'spa':
            combinations = dex.calculate_special_attack_ev_and_nature_combinations_from_species(species, target_value, iv, level)
        elif stat_name == 'spd':
            combinations = dex.calculate_special_defense_ev_and_nature_combinations_from_species(species, target_value, iv, level)
        elif stat_name == 'spe':
            combinations = dex.calculate_speed_ev_and_nature_combinations_from_species(species, target_value, iv, level)
        
        print(f"   {stat_name.upper()} {target_value}: {len(combinations)} combination(s)")
        for i, (ev, nature) in enumerate(combinations[:3], 1):  # Show first 3 combinations
            nature_name = "Hindering" if nature == 0.9 else "Neutral" if nature == 1.0 else "Beneficial"
            print(f"     {i}. EV: {ev}, Nature: {nature_name} ({nature})")
        
        combinations_passed = len(combinations) > 0
        print_result(f"{stat_name.upper()} combinations", combinations_passed, f"Found {len(combinations)} combination(s)")
    
    # Test Attack stat with minimal IVs and EVs
    print(f"   ATTACK {target_attack} (minimal IVs/EVs):")
    attack_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(species, target_attack, attack_iv, level)
    print(f"   Found {len(attack_combinations)} combination(s)")
    for i, (ev, nature) in enumerate(attack_combinations[:3], 1):  # Show first 3 combinations
        nature_name = "Hindering" if nature == 0.9 else "Neutral" if nature == 1.0 else "Beneficial"
        print(f"     {i}. EV: {ev}, Nature: {nature_name} ({nature})")
    
    attack_combinations_passed = len(attack_combinations) > 0
    print_result("ATTACK combinations", attack_combinations_passed, f"Found {len(attack_combinations)} combination(s)")
    
    
    print("\n=== Test Summary ===")
    print(f"All EV calculation tests completed for {species} Level {level}!")
    print("The functions should correctly calculate EV values for the specified target stats.")
