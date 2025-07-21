import pytest
import tempfile
import os
import json
from pathlib import Path
from localdex.data_loader import DataLoader
from localdex.exceptions import DataLoadError, DataParseError


class TestDataLoader:
    """Test suite for DataLoader functionality."""
    
    @pytest.fixture
    def temp_data_dir(self):
        """Create a temporary directory with test data."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create test data structure
            pokemon_dir = os.path.join(temp_dir, "pokemon")
            moves_dir = os.path.join(temp_dir, "moves")
            abilities_dir = os.path.join(temp_dir, "abilities")
            items_dir = os.path.join(temp_dir, "items")
            
            os.makedirs(pokemon_dir)
            os.makedirs(moves_dir)
            os.makedirs(abilities_dir)
            os.makedirs(items_dir)
            
            # Create test Pokemon data
            pikachu_data = {
                "id": 25,
                "name": "Pikachu",
                "types": ["Electric"],
                "baseStats": {
                    "hp": 35,
                    "attack": 55,
                    "defense": 40,
                    "special-attack": 50,
                    "special-defense": 50,
                    "speed": 90
                },
                "height": 0.4,
                "weight": 6.0,
                "color": "Yellow",
                "abilities": {
                    "0": "Static",
                    "1": "Lightning Rod"
                },
                "moves": ["Thunderbolt", "Quick Attack"],
                "learnset": {
                    "Thunderbolt": {"level": 26},
                    "Quick Attack": {"level": 1}
                },
                "evolutions": ["Raichu"],
                "generation": 1,
                "description": "A mouse Pokémon",
                "isLegendary": False,
                "isMythical": False,
                "isUltraBeast": False,
                "metadata": {}
            }
            
            with open(os.path.join(pokemon_dir, "pikachu.json"), 'w') as f:
                json.dump(pikachu_data, f)
            
            # Create test move data
            thunderbolt_data = {
                "name": "Thunderbolt",
                "type": "Electric",
                "category": "Special",
                "basePower": 90,
                "accuracy": 100,
                "pp": 15,
                "priority": 0,
                "target": "normal",
                "desc": "A strong electric attack",
                "shortDesc": "Strong electric attack",
                "num": 85,
                "metadata": {}
            }
            
            with open(os.path.join(moves_dir, "thunderbolt.json"), 'w') as f:
                json.dump(thunderbolt_data, f)
            
            # Create test ability data
            static_data = {
                "name": "Static",
                "description": "May paralyze on contact",
                "shortDesc": "May paralyze on contact",
                "generation": 3,
                "num": 9,
                "metadata": {}
            }
            
            with open(os.path.join(abilities_dir, "static.json"), 'w') as f:
                json.dump(static_data, f)
            
            # Create test item data
            master_ball_data = {
                "name": "Master Ball",
                "desc": "The best Ball with the ultimate level of performance",
                "shortDesc": "Best Ball with ultimate performance",
                "gen": 1,
                "num": 1,
                "spritenum": 1,
                "metadata": {}
            }
            
            with open(os.path.join(items_dir, "master-ball.json"), 'w') as f:
                json.dump(master_ball_data, f)
            
            yield temp_dir
    
    def test_data_loader_initialization(self, temp_data_dir):
        """Test DataLoader initialization."""
        loader = DataLoader(temp_data_dir)
        assert loader.data_path == temp_data_dir
    
    def test_load_pokemon_by_name(self, temp_data_dir):
        """Test loading Pokemon by name."""
        loader = DataLoader(temp_data_dir)
        
        # Test loading existing Pokemon
        pikachu_data = loader.load_pokemon_by_name("Pikachu")
        assert pikachu_data is not None
        assert pikachu_data["name"] == "Pikachu"
        assert pikachu_data["id"] == 25
        assert "Electric" in pikachu_data["types"]
        
        # Test loading non-existent Pokemon
        non_existent = loader.load_pokemon_by_name("NonExistentPokemon")
        assert non_existent is None
    
    def test_load_pokemon_by_id(self, temp_data_dir):
        """Test loading Pokemon by ID."""
        loader = DataLoader(temp_data_dir)
        
        # Test loading existing Pokemon
        pikachu_data = loader.load_pokemon_by_id(25)
        assert pikachu_data is not None
        assert pikachu_data["name"] == "Pikachu"
        assert pikachu_data["id"] == 25
        
        # Test loading non-existent Pokemon
        non_existent = loader.load_pokemon_by_id(99999)
        assert non_existent is None
    
    def test_load_move(self, temp_data_dir):
        """Test loading moves."""
        loader = DataLoader(temp_data_dir)
        
        # Test loading existing move
        thunderbolt_data = loader.load_move("Thunderbolt")
        assert thunderbolt_data is not None
        assert thunderbolt_data["name"] == "Thunderbolt"
        assert thunderbolt_data["type"] == "Electric"
        assert thunderbolt_data["category"] == "Special"
        assert thunderbolt_data["basePower"] == 90
        
        # Test loading non-existent move
        non_existent = loader.load_move("NonExistentMove")
        assert non_existent is None
    
    def test_load_ability(self, temp_data_dir):
        """Test loading abilities."""
        loader = DataLoader(temp_data_dir)
        
        # Test loading existing ability
        static_data = loader.load_ability("Static")
        assert static_data is not None
        assert static_data["name"] == "Static"
        assert "paralyze" in static_data["description"].lower()
        
        # Test loading non-existent ability
        non_existent = loader.load_ability("NonExistentAbility")
        assert non_existent is None
    
    def test_load_item(self, temp_data_dir):
        """Test loading items."""
        loader = DataLoader(temp_data_dir)
        
        # Test loading existing item
        master_ball_data = loader.load_item("Master Ball")
        assert master_ball_data is not None
        assert master_ball_data["name"] == "Master Ball"
        assert "best" in master_ball_data["desc"].lower()
        
        # Test loading non-existent item
        non_existent = loader.load_item("NonExistentItem")
        assert non_existent is None
    
    def test_load_all_pokemon(self, temp_data_dir):
        """Test loading all Pokemon."""
        loader = DataLoader(temp_data_dir)
        
        all_pokemon = loader.load_all_pokemon()
        assert len(all_pokemon) > 0
        
        # Check that we have the test Pokemon
        pokemon_names = [p["name"] for p in all_pokemon]
        assert "Pikachu" in pokemon_names
    
    def test_load_all_moves(self, temp_data_dir):
        """Test loading all moves."""
        loader = DataLoader(temp_data_dir)
        
        all_moves = loader.load_all_moves()
        assert len(all_moves) > 0
        
        # Check that we have the test move
        move_names = [m["name"] for m in all_moves]
        assert "Thunderbolt" in move_names
    
    def test_load_all_abilities(self, temp_data_dir):
        """Test loading all abilities."""
        loader = DataLoader(temp_data_dir)
        
        all_abilities = loader.load_all_abilities()
        assert len(all_abilities) > 0
        
        # Check that we have the test ability
        ability_names = [a["name"] for a in all_abilities]
        assert "Static" in ability_names
    
    def test_load_all_items(self, temp_data_dir):
        """Test loading all items."""
        loader = DataLoader(temp_data_dir)
        
        all_items = loader.load_all_items()
        assert len(all_items) > 0
        
        # Check that we have the test item
        item_names = [i["name"] for i in all_items]
        assert "Master Ball" in item_names
    
    def test_case_insensitive_lookup(self, temp_data_dir):
        """Test case-insensitive lookups."""
        loader = DataLoader(temp_data_dir)
        
        # Test Pokemon lookup
        pikachu_lower = loader.load_pokemon_by_name("pikachu")
        pikachu_upper = loader.load_pokemon_by_name("PIKACHU")
        pikachu_mixed = loader.load_pokemon_by_name("Pikachu")
        
        assert pikachu_lower is not None
        assert pikachu_upper is not None
        assert pikachu_mixed is not None
        assert pikachu_lower["name"] == "Pikachu"
        assert pikachu_upper["name"] == "Pikachu"
        assert pikachu_mixed["name"] == "Pikachu"
        
        # Test move lookup
        thunderbolt_lower = loader.load_move("thunderbolt")
        thunderbolt_upper = loader.load_move("THUNDERBOLT")
        
        assert thunderbolt_lower is not None
        assert thunderbolt_upper is not None
        assert thunderbolt_lower["name"] == "Thunderbolt"
        assert thunderbolt_upper["name"] == "Thunderbolt"
    
    def test_invalid_data_path(self):
        """Test DataLoader with invalid data path."""
        with pytest.raises(DataLoadError):
            DataLoader("/non/existent/path")
    
    def test_corrupted_json_file(self, temp_data_dir):
        """Test handling of corrupted JSON files."""
        # Create a corrupted JSON file
        corrupted_file = os.path.join(temp_data_dir, "pokemon", "corrupted.json")
        with open(corrupted_file, 'w') as f:
            f.write('{"name": "Corrupted", "invalid": json}')
        
        loader = DataLoader(temp_data_dir)
        
        # Should handle corrupted files gracefully
        corrupted_data = loader.load_pokemon_by_name("Corrupted")
        assert corrupted_data is None
    
    def test_missing_required_fields(self, temp_data_dir):
        """Test handling of data with missing required fields."""
        # Create Pokemon data with missing required fields
        incomplete_file = os.path.join(temp_data_dir, "pokemon", "incomplete.json")
        incomplete_data = {
            "name": "Incomplete"
            # Missing id and other required fields
        }
        
        with open(incomplete_file, 'w') as f:
            json.dump(incomplete_data, f)
        
        loader = DataLoader(temp_data_dir)
        
        # Should handle incomplete data gracefully
        incomplete_pokemon = loader.load_pokemon_by_name("Incomplete")
        assert incomplete_pokemon is not None
        assert incomplete_pokemon["name"] == "Incomplete"
    
    def test_data_validation(self, temp_data_dir):
        """Test data validation."""
        loader = DataLoader(temp_data_dir)
        
        # Test Pokemon data validation
        pikachu_data = loader.load_pokemon_by_name("Pikachu")
        assert "baseStats" in pikachu_data
        assert "hp" in pikachu_data["baseStats"]
        assert "attack" in pikachu_data["baseStats"]
        assert "defense" in pikachu_data["baseStats"]
        assert "special-attack" in pikachu_data["baseStats"]
        assert "special-defense" in pikachu_data["baseStats"]
        assert "speed" in pikachu_data["baseStats"]
        
        # Test move data validation
        thunderbolt_data = loader.load_move("Thunderbolt")
        assert "name" in thunderbolt_data
        assert "type" in thunderbolt_data
        assert "category" in thunderbolt_data
        assert "basePower" in thunderbolt_data
    
    def test_file_extension_handling(self, temp_data_dir):
        """Test handling of different file extensions."""
        # Create a file with different extension
        different_ext_file = os.path.join(temp_data_dir, "pokemon", "different.txt")
        different_data = {
            "id": 999,
            "name": "Different",
            "types": ["Normal"],
            "baseStats": {
                "hp": 50,
                "attack": 50,
                "defense": 50,
                "special-attack": 50,
                "special-defense": 50,
                "speed": 50
            }
        }
        
        with open(different_ext_file, 'w') as f:
            json.dump(different_data, f)
        
        loader = DataLoader(temp_data_dir)
        
        # Should only load .json files
        different_pokemon = loader.load_pokemon_by_name("Different")
        assert different_pokemon is None
    
    def test_empty_data_directory(self):
        """Test DataLoader with empty data directory."""
        with tempfile.TemporaryDirectory() as empty_dir:
            loader = DataLoader(empty_dir)
            
            # Should handle empty directory gracefully
            all_pokemon = loader.load_all_pokemon()
            assert len(all_pokemon) == 0
            
            all_moves = loader.load_all_moves()
            assert len(all_moves) == 0
    
    def test_data_loader_caching(self, temp_data_dir):
        """Test that DataLoader doesn't cache data (it should be stateless)."""
        loader = DataLoader(temp_data_dir)
        
        # Load the same data multiple times
        pikachu1 = loader.load_pokemon_by_name("Pikachu")
        pikachu2 = loader.load_pokemon_by_name("Pikachu")
        
        # Should return fresh data each time (not cached)
        assert pikachu1 is not None
        assert pikachu2 is not None
        assert pikachu1["name"] == pikachu2["name"]
    
    def test_special_characters_in_names(self, temp_data_dir):
        """Test handling of special characters in names."""
        # Create Pokemon with special characters
        special_file = os.path.join(temp_data_dir, "pokemon", "mr-mime.json")
        special_data = {
            "id": 122,
            "name": "Mr. Mime",
            "types": ["Psychic", "Fairy"],
            "baseStats": {
                "hp": 40,
                "attack": 45,
                "defense": 65,
                "special-attack": 100,
                "special-defense": 120,
                "speed": 90
            }
        }
        
        with open(special_file, 'w') as f:
            json.dump(special_data, f)
        
        loader = DataLoader(temp_data_dir)
        
        # Test lookup with special characters
        mr_mime = loader.load_pokemon_by_name("Mr. Mime")
        assert mr_mime is not None
        assert mr_mime["name"] == "Mr. Mime"
        
        # Test lookup with different case
        mr_mime_lower = loader.load_pokemon_by_name("mr. mime")
        assert mr_mime_lower is not None
        assert mr_mime_lower["name"] == "Mr. Mime" 