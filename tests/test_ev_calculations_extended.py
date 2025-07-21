import pytest
from localdex import LocalDex


class TestEVCalculationsExtended:
    """Extended test suite for EV calculation functionality."""
    
    @pytest.fixture
    def dex(self):
        """Create a LocalDex instance for testing."""
        return LocalDex()
    
    def test_defense_ev_calculations(self, dex):
        """Test Defense EV calculations."""
        test_species = "Blastoise"
        target_defense = 300
        
        # Test with different nature modifiers
        neutral_ev = dex.calculate_defense_ev_from_species(test_species, target_defense, 31, 100, 1.0)
        beneficial_ev = dex.calculate_defense_ev_from_species(test_species, target_defense, 31, 100, 1.1)
        hindering_ev = dex.calculate_defense_ev_from_species(test_species, target_defense, 31, 100, 0.9)
        
        # Verify calculations
        neutral_defense = dex.get_defense_stat_from_species(test_species, 31, neutral_ev, 100, 1.0)
        beneficial_defense = dex.get_defense_stat_from_species(test_species, 31, beneficial_ev, 100, 1.1)
        hindering_defense = dex.get_defense_stat_from_species(test_species, 31, hindering_ev, 100, 0.9)
        
        assert neutral_defense == target_defense
        assert beneficial_defense == target_defense
        assert hindering_defense == target_defense
    
    def test_special_attack_ev_calculations(self, dex):
        """Test Special Attack EV calculations."""
        test_species = "Alakazam"
        target_sp_atk = 350
        
        # Test with different nature modifiers
        neutral_ev = dex.calculate_special_attack_ev_from_species(test_species, target_sp_atk, 31, 100, 1.0)
        beneficial_ev = dex.calculate_special_attack_ev_from_species(test_species, target_sp_atk, 31, 100, 1.1)
        hindering_ev = dex.calculate_special_attack_ev_from_species(test_species, target_sp_atk, 31, 100, 0.9)
        
        # Verify calculations
        neutral_sp_atk = dex.get_special_attack_stat_from_species(test_species, 31, neutral_ev, 100, 1.0)
        beneficial_sp_atk = dex.get_special_attack_stat_from_species(test_species, 31, beneficial_ev, 100, 1.1)
        hindering_sp_atk = dex.get_special_attack_stat_from_species(test_species, 31, hindering_ev, 100, 0.9)
        
        assert neutral_sp_atk == target_sp_atk
        assert beneficial_sp_atk == target_sp_atk
        assert hindering_sp_atk == target_sp_atk
    
    def test_special_defense_ev_calculations(self, dex):
        """Test Special Defense EV calculations."""
        test_species = "Blissey"
        target_sp_def = 400
        
        # Test with different nature modifiers
        neutral_ev = dex.calculate_special_defense_ev_from_species(test_species, target_sp_def, 31, 100, 1.0)
        beneficial_ev = dex.calculate_special_defense_ev_from_species(test_species, target_sp_def, 31, 100, 1.1)
        hindering_ev = dex.calculate_special_defense_ev_from_species(test_species, target_sp_def, 31, 100, 0.9)
        
        # Verify calculations
        neutral_sp_def = dex.get_special_defense_stat_from_species(test_species, 31, neutral_ev, 100, 1.0)
        beneficial_sp_def = dex.get_special_defense_stat_from_species(test_species, 31, beneficial_ev, 100, 1.1)
        hindering_sp_def = dex.get_special_defense_stat_from_species(test_species, 31, hindering_ev, 100, 0.9)
        
        assert neutral_sp_def == target_sp_def
        assert beneficial_sp_def == target_sp_def
        assert hindering_sp_def == target_sp_def
    
    def test_defense_ev_and_nature_combinations(self, dex):
        """Test Defense EV and nature combinations."""
        test_species = "Blastoise"
        target_defense = 300
        
        combinations = dex.calculate_defense_ev_and_nature_combinations_from_species(test_species, target_defense, 31, 100)
        assert len(combinations) > 0
        
        # Verify each combination produces the target stat
        for ev, nature in combinations:
            calculated_defense = dex.get_defense_stat_from_species(test_species, 31, ev, 100, nature)
            assert calculated_defense == target_defense
    
    def test_special_attack_ev_and_nature_combinations(self, dex):
        """Test Special Attack EV and nature combinations."""
        test_species = "Alakazam"
        target_sp_atk = 350
        
        combinations = dex.calculate_special_attack_ev_and_nature_combinations_from_species(test_species, target_sp_atk, 31, 100)
        assert len(combinations) > 0
        
        # Verify each combination produces the target stat
        for ev, nature in combinations:
            calculated_sp_atk = dex.get_special_attack_stat_from_species(test_species, 31, ev, 100, nature)
            assert calculated_sp_atk == target_sp_atk
    
    def test_special_defense_ev_and_nature_combinations(self, dex):
        """Test Special Defense EV and nature combinations."""
        test_species = "Blissey"
        target_sp_def = 400
        
        combinations = dex.calculate_special_defense_ev_and_nature_combinations_from_species(test_species, target_sp_def, 31, 100)
        assert len(combinations) > 0
        
        # Verify each combination produces the target stat
        for ev, nature in combinations:
            calculated_sp_def = dex.get_special_defense_stat_from_species(test_species, 31, ev, 100, nature)
            assert calculated_sp_def == target_sp_def
    
    def test_all_stat_ev_calculations(self, dex):
        """Test EV calculations for all stats."""
        test_species = "Charizard"
        target_stats = {
            'hp': 300,
            'attack': 280,
            'defense': 250,
            'special_attack': 320,
            'special_defense': 250,
            'speed': 328
        }
        
        ivs = {
            'hp': 31,
            'attack': 31,
            'defense': 31,
            'special_attack': 31,
            'special_defense': 31,
            'speed': 31
        }
        
        # Calculate EVs for each stat
        hp_ev = dex.calculate_hp_ev_from_species(test_species, target_stats['hp'], ivs['hp'], 100)
        attack_ev = dex.calculate_attack_ev_from_species(test_species, target_stats['attack'], ivs['attack'], 100, 1.1)
        defense_ev = dex.calculate_defense_ev_from_species(test_species, target_stats['defense'], ivs['defense'], 100, 1.0)
        sp_atk_ev = dex.calculate_special_attack_ev_from_species(test_species, target_stats['special_attack'], ivs['special_attack'], 100, 1.1)
        sp_def_ev = dex.calculate_special_defense_ev_from_species(test_species, target_stats['special_defense'], ivs['special_defense'], 100, 1.0)
        speed_ev = dex.calculate_speed_ev_from_species(test_species, target_stats['speed'], ivs['speed'], 100, 1.1)
        
        # Verify calculations
        calculated_hp = dex.get_hp_stat_from_species(test_species, ivs['hp'], hp_ev, 100)
        calculated_attack = dex.get_attack_stat_from_species(test_species, ivs['attack'], attack_ev, 100, 1.1)
        calculated_defense = dex.get_defense_stat_from_species(test_species, ivs['defense'], defense_ev, 100, 1.0)
        calculated_sp_atk = dex.get_special_attack_stat_from_species(test_species, ivs['special_attack'], sp_atk_ev, 100, 1.1)
        calculated_sp_def = dex.get_special_defense_stat_from_species(test_species, ivs['special_defense'], sp_def_ev, 100, 1.0)
        calculated_speed = dex.get_speed_stat_from_species(test_species, ivs['speed'], speed_ev, 100, 1.1)
        
        assert calculated_hp == target_stats['hp']
        assert calculated_attack == target_stats['attack']
        assert calculated_defense == target_stats['defense']
        assert calculated_sp_atk == target_stats['special_attack']
        assert calculated_sp_def == target_stats['special_defense']
        assert calculated_speed == target_stats['speed']
    
    def test_bulk_ev_calculation_all_stats(self, dex):
        """Test bulk EV calculation with all stats."""
        test_species = "Charizard"
        target_stats = {
            'hp': 300,
            'attack': 280,
            'defense': 250,
            'special_attack': 320,
            'special_defense': 250,
            'speed': 328
        }
        
        ivs = {
            'hp': 31,
            'attack': 31,
            'defense': 31,
            'special_attack': 31,
            'special_defense': 31,
            'speed': 31
        }
        
        all_evs = dex.calculate_all_evs_from_species(test_species, target_stats, ivs, 100, 1.1)
        
        # Verify each stat
        bulk_hp = dex.get_hp_stat_from_species(test_species, ivs['hp'], all_evs['hp'], 100)
        bulk_attack = dex.get_attack_stat_from_species(test_species, ivs['attack'], all_evs['attack'], 100, 1.1)
        bulk_defense = dex.get_defense_stat_from_species(test_species, ivs['defense'], all_evs['defense'], 100, 1.1)
        bulk_sp_atk = dex.get_special_attack_stat_from_species(test_species, ivs['special_attack'], all_evs['special_attack'], 100, 1.1)
        bulk_sp_def = dex.get_special_defense_stat_from_species(test_species, ivs['special_defense'], all_evs['special_defense'], 100, 1.1)
        bulk_speed = dex.get_speed_stat_from_species(test_species, ivs['speed'], all_evs['speed'], 100, 1.1)
        
        assert bulk_hp == target_stats['hp']
        assert bulk_attack == target_stats['attack']
        assert bulk_defense == target_stats['defense']
        assert bulk_sp_atk == target_stats['special_attack']
        assert bulk_sp_def == target_stats['special_defense']
        assert bulk_speed == target_stats['speed']
    
    def test_ev_calculations_with_different_levels(self, dex):
        """Test EV calculations with different Pokemon levels."""
        test_species = "Pikachu"
        target_speed = 150
        
        # Test different levels
        level_50_ev = dex.calculate_speed_ev_from_species(test_species, target_speed, 31, 50, 1.0)
        level_75_ev = dex.calculate_speed_ev_from_species(test_species, target_speed, 31, 75, 1.0)
        level_100_ev = dex.calculate_speed_ev_from_species(test_species, target_speed, 31, 100, 1.0)
        
        # Verify calculations
        level_50_speed = dex.get_speed_stat_from_species(test_species, 31, level_50_ev, 50, 1.0)
        level_75_speed = dex.get_speed_stat_from_species(test_species, 31, level_75_ev, 75, 1.0)
        level_100_speed = dex.get_speed_stat_from_species(test_species, 31, level_100_ev, 100, 1.0)
        
        assert level_50_speed == target_speed
        assert level_75_speed == target_speed
        assert level_100_speed == target_speed
    
    def test_ev_calculations_with_different_ivs(self, dex):
        """Test EV calculations with different IV values."""
        test_species = "Charizard"
        target_attack = 280
        
        # Test different IVs
        iv_0_ev = dex.calculate_attack_ev_from_species(test_species, target_attack, 0, 100, 1.1)
        iv_15_ev = dex.calculate_attack_ev_from_species(test_species, target_attack, 15, 100, 1.1)
        iv_31_ev = dex.calculate_attack_ev_from_species(test_species, target_attack, 31, 100, 1.1)
        
        # Verify calculations
        iv_0_attack = dex.get_attack_stat_from_species(test_species, 0, iv_0_ev, 100, 1.1)
        iv_15_attack = dex.get_attack_stat_from_species(test_species, 15, iv_15_ev, 100, 1.1)
        iv_31_attack = dex.get_attack_stat_from_species(test_species, 31, iv_31_ev, 100, 1.1)
        
        assert iv_0_attack == target_attack
        assert iv_15_attack == target_attack
        assert iv_31_attack == target_attack
    
    def test_impossible_stats_return_max_evs(self, dex):
        """Test that impossible stats return maximum EVs."""
        test_species = "Magikarp"
        
        # Test with impossible stats
        impossible_attack = 999
        impossible_speed = 999
        
        attack_ev = dex.calculate_attack_ev_from_species(test_species, impossible_attack, 31, 100, 1.1)
        speed_ev = dex.calculate_speed_ev_from_species(test_species, impossible_speed, 31, 100, 1.1)
        
        # Should return maximum EVs (252)
        assert attack_ev == 252
        assert speed_ev == 252
    
    def test_minimum_stats_return_zero_evs(self, dex):
        """Test that very low stats return zero EVs."""
        test_species = "Blissey"
        
        # Test with very low stats
        low_attack = 50
        low_speed = 50
        
        attack_ev = dex.calculate_attack_ev_from_species(test_species, low_attack, 31, 100, 1.1)
        speed_ev = dex.calculate_speed_ev_from_species(test_species, low_speed, 31, 100, 1.1)
        
        # Should return minimum EVs (0)
        assert attack_ev == 0
        assert speed_ev == 0
    
    def test_ev_calculations_edge_cases(self, dex):
        """Test EV calculations with edge cases."""
        test_species = "Charizard"
        
        # Test level 1 Pokemon
        level1_hp = dex.calculate_hp_ev_from_species(test_species, 20, 31, 1)
        level1_attack = dex.calculate_attack_ev_from_species(test_species, 10, 31, 1, 1.0)
        
        # Verify calculations
        level1_hp_result = dex.get_hp_stat_from_species(test_species, 31, level1_hp, 1)
        level1_attack_result = dex.get_attack_stat_from_species(test_species, 31, level1_attack, 1, 1.0)
        
        assert level1_hp_result == 20
        assert level1_attack_result == 10
        
        # Test with zero IVs
        zero_iv_hp = dex.calculate_hp_ev_from_species(test_species, 200, 0, 100)
        zero_iv_attack = dex.calculate_attack_ev_from_species(test_species, 150, 0, 100, 1.0)
        
        # Verify calculations
        zero_iv_hp_result = dex.get_hp_stat_from_species(test_species, 0, zero_iv_hp, 100)
        zero_iv_attack_result = dex.get_attack_stat_from_species(test_species, 0, zero_iv_attack, 100, 1.0)
        
        assert zero_iv_hp_result == 200
        assert zero_iv_attack_result == 150
    
    def test_ev_combinations_with_different_levels(self, dex):
        """Test EV combinations with different levels."""
        test_species = "Pikachu"
        target_speed = 150
        
        # Test combinations at different levels
        level_50_combinations = dex.calculate_speed_ev_and_nature_combinations_from_species(test_species, target_speed, 31, 50)
        level_100_combinations = dex.calculate_speed_ev_and_nature_combinations_from_species(test_species, target_speed, 31, 100)
        
        # Both should have combinations
        assert len(level_50_combinations) > 0
        assert len(level_100_combinations) > 0
        
        # Verify each combination produces the target stat
        for ev, nature in level_50_combinations:
            calculated_speed = dex.get_speed_stat_from_species(test_species, 31, ev, 50, nature)
            assert calculated_speed == target_speed
        
        for ev, nature in level_100_combinations:
            calculated_speed = dex.get_speed_stat_from_species(test_species, 31, ev, 100, nature)
            assert calculated_speed == target_speed
    
    def test_ev_combinations_with_different_ivs(self, dex):
        """Test EV combinations with different IVs."""
        test_species = "Charizard"
        target_attack = 250
        
        # Test combinations with different IVs
        low_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, target_attack, 0, 100)
        high_iv_combinations = dex.calculate_attack_ev_and_nature_combinations_from_species(test_species, target_attack, 31, 100)
        
        # Both should have combinations
        assert len(low_iv_combinations) > 0
        assert len(high_iv_combinations) > 0
        
        # Verify each combination produces the target stat
        for ev, nature in low_iv_combinations:
            calculated_attack = dex.get_attack_stat_from_species(test_species, 0, ev, 100, nature)
            assert calculated_attack == target_attack
        
        for ev, nature in high_iv_combinations:
            calculated_attack = dex.get_attack_stat_from_species(test_species, 31, ev, 100, nature)
            assert calculated_attack == target_attack 