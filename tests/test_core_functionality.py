import pytest
from localdex import LocalDex
from localdex.exceptions import PokemonNotFoundError, MoveNotFoundError, AbilityNotFoundError, ItemNotFoundError


class TestCoreFunctionality:
    """Test suite for core LocalDex functionality."""
    
    @pytest.fixture
    def dex(self):
        """Create a LocalDex instance for testing."""
        return LocalDex()
    
    def test_get_pokemon_by_name(self, dex):
        """Test getting Pokemon by name."""
        # Test with exact name
        pikachu = dex.get_pokemon("Pikachu")
        assert pikachu.name == "Pikachu"
        assert pikachu.id == 25
        assert "Electric" in pikachu.types
        
        # Test with case-insensitive name
        charizard = dex.get_pokemon("charizard")
        assert charizard.name == "Charizard"
        assert "Fire" in charizard.types
        assert "Flying" in charizard.types
    
    def test_get_pokemon_by_id(self, dex):
        """Test getting Pokemon by ID."""
        pikachu = dex.get_pokemon(25)
        assert pikachu.name == "Pikachu"
        assert pikachu.id == 25
        
        charizard = dex.get_pokemon(6)
        assert charizard.name == "Charizard"
        assert charizard.id == 6
    
    def test_get_pokemon_generic(self, dex):
        """Test the generic get_pokemon method."""
        # Test with name
        pikachu = dex.get_pokemon("Pikachu")
        assert pikachu.name == "Pikachu"
        
        # Test with ID
        charizard = dex.get_pokemon(6)
        assert charizard.name == "Charizard"
    
    def test_pokemon_not_found(self, dex):
        """Test that appropriate exceptions are raised for non-existent Pokemon."""
        with pytest.raises(PokemonNotFoundError):
            dex.get_pokemon("NonExistentPokemon")
        
        with pytest.raises(PokemonNotFoundError):
            dex.get_pokemon(99999)
    
    def test_get_move(self, dex):
        """Test getting moves by name."""
        thunderbolt = dex.get_move("Thunderbolt")
        assert thunderbolt.name == "Thunderbolt"
        assert thunderbolt.type == "Electric"
        assert thunderbolt.category == "Special"
        assert thunderbolt.base_power == 90
        
        # Test case-insensitive
        fire_blast = dex.get_move("fire blast")
        assert fire_blast.name == "Fire Blast"
        assert fire_blast.type == "Fire"
    
    def test_move_not_found(self, dex):
        """Test that appropriate exceptions are raised for non-existent moves."""
        with pytest.raises(MoveNotFoundError):
            dex.get_move("NonExistentMove")
    
    def test_get_ability(self, dex):
        """Test getting abilities by name."""
        lightning_rod = dex.get_ability("Lightning Rod")
        assert lightning_rod.name == "Lightning Rod"
        assert lightning_rod.description is not None
        
        # Test case-insensitive
        blaze = dex.get_ability("blaze")
        assert blaze.name == "Blaze"
    
    def test_ability_not_found(self, dex):
        """Test that appropriate exceptions are raised for non-existent abilities."""
        with pytest.raises(AbilityNotFoundError):
            dex.get_ability("NonExistentAbility")
    
    def test_get_item(self, dex):
        """Test getting items by name."""
        master_ball = dex.get_item("Master Ball")
        assert master_ball.name == "Master Ball"
        assert master_ball.description is not None
        
        # Test case-insensitive
        ultra_ball = dex.get_item("ultra ball")
        assert ultra_ball.name == "Ultra Ball"
    
    def test_item_not_found(self, dex):
        """Test that appropriate exceptions are raised for non-existent items."""
        with pytest.raises(ItemNotFoundError):
            dex.get_item("NonExistentItem")
    
    def test_get_all_pokemon(self, dex):
        """Test getting all Pokemon."""
        all_pokemon = dex.get_all_pokemon()
        assert len(all_pokemon) > 0
        
        # Check that we have some well-known Pokemon
        pokemon_names = [p.name for p in all_pokemon]
        assert "Pikachu" in pokemon_names
        assert "Charizard" in pokemon_names
        assert "Blastoise" in pokemon_names
    
    def test_get_all_moves(self, dex):
        """Test getting all moves."""
        all_moves = dex.get_all_moves()
        assert len(all_moves) > 0
        
        # Check that we have some well-known moves
        move_names = [m.name for m in all_moves]
        assert "Thunderbolt" in move_names
        assert "Fire Blast" in move_names
        assert "Earthquake" in move_names
    
    def test_get_all_abilities(self, dex):
        """Test getting all abilities."""
        all_abilities = dex.get_all_abilities()
        assert len(all_abilities) > 0
        
        # Check that we have some well-known abilities
        ability_names = [a.name for a in all_abilities]
        assert "Lightning Rod" in ability_names
        assert "Blaze" in ability_names
    
    def test_get_all_items(self, dex):
        """Test getting all items."""
        all_items = dex.get_all_items()
        assert len(all_items) > 0
        
        # Check that we have some well-known items
        item_names = [i.name for i in all_items]
        assert "Master Ball" in item_names
        assert "Ultra Ball" in item_names
    
    def test_search_pokemon_by_type(self, dex):
        """Test searching Pokemon by type."""
        fire_pokemon = dex.search_pokemon(type="Fire")
        assert len(fire_pokemon) > 0
        
        for pokemon in fire_pokemon:
            assert "Fire" in pokemon.types
    
    def test_search_pokemon_by_generation(self, dex):
        """Test searching Pokemon by generation."""
        gen1_pokemon = dex.search_pokemon(generation=1)
        assert len(gen1_pokemon) > 0
        
        for pokemon in gen1_pokemon:
            assert pokemon.generation == 1
    
    def test_search_pokemon_by_legendary(self, dex):
        """Test searching legendary Pokemon."""
        legendary_pokemon = dex.search_pokemon(is_legendary=True)
        assert len(legendary_pokemon) > 0
        
        for pokemon in legendary_pokemon:
            assert pokemon.is_legendary
    
    def test_search_pokemon_by_stats(self, dex):
        """Test searching Pokemon by stat requirements."""
        high_attack = dex.search_pokemon(min_attack=100)
        assert len(high_attack) > 0
        
        for pokemon in high_attack:
            assert pokemon.base_stats.attack >= 100
    
    def test_search_pokemon_multiple_filters(self, dex):
        """Test searching Pokemon with multiple filters."""
        fire_gen1 = dex.search_pokemon(type="Fire", generation=1)
        assert len(fire_gen1) > 0
        
        for pokemon in fire_gen1:
            assert "Fire" in pokemon.types
            assert pokemon.generation == 1
    
    def test_cache_functionality(self, dex):
        """Test caching functionality."""
        # Get cache stats before any operations
        initial_stats = dex.get_cache_stats()
        
        # Get a Pokemon (should cache it)
        pikachu1 = dex.get_pokemon("Pikachu")
        stats_after_pokemon = dex.get_cache_stats()
        
        # Get the same Pokemon again (should use cache)
        pikachu2 = dex.get_pokemon("Pikachu")
        stats_after_cache = dex.get_cache_stats()
        
        # Cache stats should be the same (no new cache entries)
        assert stats_after_cache == stats_after_pokemon
        
        # Clear cache
        dex.clear_cache()
        final_stats = dex.get_cache_stats()
        
        # All cache counts should be 0
        for count in final_stats.values():
            assert count == 0
    
    def test_cache_disabled(self):
        """Test LocalDex with caching disabled."""
        dex_no_cache = LocalDex(enable_caching=False)
        
        # Should still work without caching
        pikachu = dex_no_cache.get_pokemon("Pikachu")
        assert pikachu.name == "Pikachu"
        
        # Cache stats should be empty
        stats = dex_no_cache.get_cache_stats()
        for count in stats.values():
            assert count == 0
    
    def test_substitute_health_calculation(self, dex):
        """Test substitute health calculation."""
        # Test with a known Pokemon
        substitute_hp = dex.get_substitute_health_from_species("Charizard", 31, 252, 100)
        
        # Calculate expected value
        max_hp = dex.get_hp_stat_from_species("Charizard", 31, 252, 100)
        expected_substitute = int(max_hp / 4)
        
        assert substitute_hp == expected_substitute
        
        # Test with different EVs
        substitute_hp_low = dex.get_substitute_health_from_species("Charizard", 31, 0, 100)
        max_hp_low = dex.get_hp_stat_from_species("Charizard", 31, 0, 100)
        expected_substitute_low = int(max_hp_low / 4)
        
        assert substitute_hp_low == expected_substitute_low
    
    def test_pokemon_properties(self, dex):
        """Test Pokemon object properties."""
        charizard = dex.get_pokemon("Charizard")
        
        # Test type properties
        assert charizard.primary_type == "Fire"
        assert charizard.secondary_type == "Flying"
        assert charizard.is_dual_type
        
        # Test stat properties
        assert charizard.best_attack_stat == max(charizard.base_stats.attack, charizard.base_stats.special_attack)
        assert charizard.best_defense_stat == max(charizard.base_stats.defense, charizard.base_stats.special_defense)
        
        # Test attacker type
        if charizard.base_stats.attack > charizard.base_stats.special_attack:
            assert charizard.is_physical_attacker
        else:
            assert charizard.is_special_attacker
    
    def test_move_properties(self, dex):
        """Test Move object properties."""
        thunderbolt = dex.get_move("Thunderbolt")
        
        # Test category properties
        assert thunderbolt.is_special
        assert not thunderbolt.is_physical
        assert not thunderbolt.is_status
        
        earthquake = dex.get_move("Earthquake")
        assert earthquake.is_physical
        assert not earthquake.is_special
        
        # Test type effectiveness (simplified)
        effectiveness = thunderbolt.get_effectiveness_against(["Water"])
        assert effectiveness > 1.0  # Should be super effective
    
    def test_item_properties(self, dex):
        """Test Item object properties."""
        master_ball = dex.get_item("Master Ball")
        
        # Test basic properties
        assert master_ball.has_description
        assert master_ball.description is not None
    
    def test_search_with_name_contains(self, dex):
        """Test searching Pokemon by name containing text."""
        char_pokemon = dex.search_pokemon(name_contains="char")
        assert len(char_pokemon) > 0
        
        for pokemon in char_pokemon:
            assert "char" in pokemon.name.lower()
    
    def test_search_with_mythical(self, dex):
        """Test searching mythical Pokemon."""
        mythical_pokemon = dex.search_pokemon(is_mythical=True)
        assert len(mythical_pokemon) > 0
        
        for pokemon in mythical_pokemon:
            assert pokemon.is_mythical
    
    def test_search_with_ultra_beast(self, dex):
        """Test searching ultra beasts."""
        ultra_beasts = dex.search_pokemon(is_ultra_beast=True)
        # Note: This might be empty if no ultra beasts are in the data
        for pokemon in ultra_beasts:
            assert pokemon.is_ultra_beast
    
    def test_pokemon_evolution_data(self, dex):
        """Test Pokemon evolution data."""
        # Test a Pokemon with evolution data
        charmander = dex.get_pokemon("Charmander")
        
        # Check that evolution data exists (even if empty)
        assert hasattr(charmander, 'evolutions')
        assert hasattr(charmander, 'prevo')
        assert hasattr(charmander, 'evo_level')
    
    def test_pokemon_ability_data(self, dex):
        """Test Pokemon ability data."""
        pikachu = dex.get_pokemon("Pikachu")
        
        # Check that abilities exist
        assert hasattr(pikachu, 'abilities')
        assert isinstance(pikachu.abilities, dict)
    
    def test_pokemon_move_data(self, dex):
        """Test Pokemon move data."""
        pikachu = dex.get_pokemon("Pikachu")
        
        # Check that moves exist
        assert hasattr(pikachu, 'moves')
        assert isinstance(pikachu.moves, list)
        
        # Check that learnset exists
        assert hasattr(pikachu, 'learnset')
        assert isinstance(pikachu.learnset, dict)
    
    def test_base_stats_properties(self, dex):
        """Test BaseStats object properties."""
        charizard = dex.get_pokemon("Charizard")
        base_stats = charizard.base_stats
        
        # Test total calculation
        expected_total = (base_stats.hp + base_stats.attack + base_stats.defense + 
                         base_stats.special_attack + base_stats.special_defense + base_stats.speed)
        assert base_stats.total == expected_total
        
        # Test average calculation
        expected_average = expected_total / 6.0
        assert base_stats.average == expected_average
    
    def test_pokemon_metadata(self, dex):
        """Test Pokemon metadata."""
        pikachu = dex.get_pokemon("Pikachu")
        
        # Check that metadata exists
        assert hasattr(pikachu, 'metadata')
        assert isinstance(pikachu.metadata, dict)
        
        # Check other metadata fields
        assert hasattr(pikachu, 'height')
        assert hasattr(pikachu, 'weight')
        assert hasattr(pikachu, 'color')
        assert hasattr(pikachu, 'egg_groups')
        assert hasattr(pikachu, 'gender_ratio') 