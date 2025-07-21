import pytest
from localdex import LocalDex


class TestEVCalculations:
    """Test suite for EV calculation functionality."""
    
    @pytest.fixture
    def dex(self):
        """Create a LocalDex instance for testing."""
        return LocalDex()
    
    @pytest.fixture
    def zamazenta_base_attack(self, dex):
        """Get Zamazenta's base attack stat."""
        return dex.get_base_stats_from_species('Zamazenta-*').attack
    
    def test_hp_ev_calculation(self, dex):
        """Test basic HP EV calculation."""
        # Calculate target HP with known EVs
        test_hp = dex.get_hp_stat_from_species('Zamazenta-*', 31, 144, 100)
        
        # Calculate EV from target HP
        calculated_ev = dex.calculate_hp_ev(
            total_hp=test_hp,
            base_hp=dex.get_base_stats_from_species('Zamazenta-*').hp,
            iv=31,
            level=100
        )
        
        assert calculated_ev == 144
    
    def test_attack_ev_with_different_natures(self, dex, zamazenta_base_attack):
        """Test Attack EV calculation with different nature modifiers."""
        # Test neutral nature
        neutral_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 1.0)
        neutral_ev = dex.calculate_attack_ev(neutral_attack, zamazenta_base_attack, 31, 100, 1.0)
        assert neutral_ev == 252
        
        # Test beneficial nature
        beneficial_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 1.1)
        beneficial_ev = dex.calculate_attack_ev(beneficial_attack, zamazenta_base_attack, 31, 100, 1.1)
        assert beneficial_ev == 252
        
        # Test hindering nature
        hindering_attack = dex.get_attack_stat_from_species('Zamazenta-*', 31, 252, 100, 0.9)
        hindering_ev = dex.calculate_attack_ev(hindering_attack, zamazenta_base_attack, 31, 100, 0.9)
        assert hindering_ev == 252
    
    def test_species_based_ev_calculations(self, dex):
        """Test species-based EV calculations."""
        test_species = "Charizard"
        target_hp = 300
        target_attack = 280
        target_speed = 299
        
        # Calculate EVs
        hp_ev = dex.calculate_hp_ev_from_species(test_species, target_hp, 31, 100)
        attack_ev = dex.calculate_attack_ev_from_species(test_species, target_attack, 31, 100, 1.1)
        speed_ev = dex.calculate_speed_ev_from_species(test_species, target_speed, 31, 100, 1.0)
        
        # Verify calculations
        calculated_hp = dex.get_hp_stat_from_species(test_species, 31, hp_ev, 100)
        calculated_attack = dex.get_attack_stat_from_species(test_species, 31, attack_ev, 100, 1.1)
        calculated_speed = dex.get_speed_stat_from_species(test_species, 31, speed_ev, 100, 1.0)
        
        assert calculated_hp == target_hp
        assert calculated_attack == target_attack
        assert calculated_speed == target_speed
    
    def test_ev_and_nature_combinations(self, dex):
        """Test EV and nature combination functions."""
        test_species = "Charizard"
        
        # Test achievable attack combinations
        test_attack = 280
        combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, test_attack, 31, 100)
        assert len(combinations) > 0
        
        # Test HP combinations (should always be 1)
        target_hp = 300
        hp_combinations = dex.calculate_hp_ev_and_nature_combinations_from_species(test_species, target_hp, 31, 100)
        assert len(hp_combinations) == 1
        assert hp_combinations[0][1] == 1.0  # HP not affected by nature
        
        # Test impossible stat
        impossible_attack = 999
        impossible_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, impossible_attack, 31, 100)
        assert len(impossible_combinations) == 0
    
    def test_bulk_ev_calculation(self, dex):
        """Test bulk EV calculation for multiple stats."""
        test_species = "Charizard"
        target_stats = {
            'hp': 300,
            'attack': 280,
            'speed': 328  # Achievable with beneficial nature
        }
        
        ivs = {
            'hp': 31,
            'attack': 31,
            'speed': 31
        }
        
        all_evs = dex.calculate_all_evs_from_species(test_species, target_stats, ivs, 100, 1.1)
        
        # Verify each stat
        bulk_hp = dex.get_hp_stat_from_species(test_species, ivs['hp'], all_evs['hp'], 100)
        bulk_attack = dex.get_attack_stat_from_species(test_species, ivs['attack'], all_evs['attack'], 100, 1.1)
        bulk_speed = dex.get_speed_stat_from_species(test_species, ivs['speed'], all_evs['speed'], 100, 1.1)
        
        assert bulk_hp == target_stats['hp']
        assert bulk_attack == target_stats['attack']
        assert bulk_speed == target_stats['speed']
    
    def test_different_pokemon_and_levels(self, dex):
        """Test EV calculations with different Pokemon and levels."""
        test_cases = [
            ("Pikachu", 50, 150, 31),
            ("Blastoise", 100, 250, 31),
            ("Garchomp", 75, 250, 31),
        ]
        
        for species, level, target_speed, iv in test_cases:
            speed_combinations = dex.calculate_speed_ev_and_nature_combinations_from_species(species, target_speed, iv, level)
            assert len(speed_combinations) > 0
    
    def test_edge_cases(self, dex):
        """Test edge cases for EV calculations."""
        test_species = "Charizard"
        
        # Test with different IVs
        low_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, 250, 0, 100)
        high_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, 250, 31, 100)
        
        assert len(low_iv_combinations) > 0
        assert len(high_iv_combinations) > 0
        
        # Test level 1 Pokemon
        level1_combinations = dex.calculate_hp_ev_and_nature_combinations_from_species("Magikarp", 20, 31, 1)
        assert len(level1_combinations) == 1
    
    def test_invalid_inputs(self, dex):
        """Test EV calculation functions with invalid inputs."""
        with pytest.raises(ValueError):
            dex.calculate_hp_ev(100, 50, 31, 0)  # Invalid level
        
        with pytest.raises(ValueError):
            dex.calculate_other_stat_ev(100, 50, 31, 0, 1.0)  # Invalid level
        
        with pytest.raises(ValueError):
            dex.calculate_other_stat_ev(100, 50, 31, 100, 0.0)  # Invalid nature modifier
    
    def test_ev_range_limits(self, dex):
        """Test that calculated EVs are within valid range (0-252)."""
        test_species = "Charizard"
        
        # Test with very high target stats
        high_attack = dex.calculate_attack_ev_from_species(test_species, 999, 31, 100, 1.1)
        assert 0 <= high_attack <= 252
        
        # Test with very low target stats
        low_attack = dex.calculate_attack_ev_from_species(test_species, 50, 31, 100, 1.1)
        assert 0 <= low_attack <= 252
    
    def test_forward_reverse_consistency(self, dex):
        """Test that forward and reverse calculations are consistent."""
        test_species = "Charizard"
        base_stats = dex.get_base_stats_from_species(test_species)
        
        # Test HP
        test_ev = 100
        calculated_hp = dex.calculate_hp(base_stats.hp, 31, test_ev, 100)
        reverse_ev = dex.calculate_hp_ev(calculated_hp, base_stats.hp, 31, 100)
        assert reverse_ev == test_ev
        
        # Test Attack
        test_ev = 150
        calculated_attack = dex.calculate_other_stat(base_stats.attack, 31, test_ev, 100, 1.1)
        reverse_ev = dex.calculate_other_stat_ev(calculated_attack, base_stats.attack, 31, 100, 1.1)
        assert reverse_ev == test_ev 