import pytest
import sys
from io import StringIO
from unittest.mock import patch, MagicMock
from localdex.cli import main


class TestCLI:
    """Test suite for CLI functionality."""
    
    def test_pokemon_command(self):
        """Test the pokemon command."""
        with patch('sys.argv', ['localdex', 'pokemon', 'Pikachu']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Pikachu"
                    mock_pokemon.id = 25
                    mock_pokemon.types = ["Electric"]
                    mock_pokemon.base_stats.hp = 35
                    mock_pokemon.base_stats.attack = 55
                    mock_pokemon.base_stats.defense = 40
                    mock_pokemon.base_stats.special_attack = 50
                    mock_pokemon.base_stats.special_defense = 50
                    mock_pokemon.base_stats.speed = 90
                    mock_instance.get_pokemon.return_value = mock_pokemon
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Pikachu" in output
                    assert "Electric" in output
    
    def test_pokemon_command_by_id(self):
        """Test the pokemon command with ID."""
        with patch('sys.argv', ['localdex', 'pokemon', '25']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Pikachu"
                    mock_pokemon.id = 25
                    mock_pokemon.types = ["Electric"]
                    mock_instance.get_pokemon.return_value = mock_pokemon
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Pikachu" in output
    
    def test_pokemon_command_json_format(self):
        """Test the pokemon command with JSON format."""
        with patch('sys.argv', ['localdex', 'pokemon', 'Pikachu', '--format', 'json']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Pikachu"
                    mock_pokemon.id = 25
                    mock_pokemon.types = ["Electric"]
                    mock_instance.get_pokemon.return_value = mock_pokemon
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    # Should contain JSON output
                    assert '"name": "Pikachu"' in output or '"id": 25' in output
    
    def test_search_command_by_type(self):
        """Test the search command with type filter."""
        with patch('sys.argv', ['localdex', 'search', '--type', 'Fire']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Charizard"
                    mock_pokemon.types = ["Fire", "Flying"]
                    mock_instance.search_pokemon.return_value = [mock_pokemon]
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Charizard" in output
                    mock_instance.search_pokemon.assert_called_with(type="Fire")
    
    def test_search_command_by_generation(self):
        """Test the search command with generation filter."""
        with patch('sys.argv', ['localdex', 'search', '--generation', '1']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Pikachu"
                    mock_pokemon.generation = 1
                    mock_instance.search_pokemon.return_value = [mock_pokemon]
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Pikachu" in output
                    mock_instance.search_pokemon.assert_called_with(generation=1)
    
    def test_search_command_legendary(self):
        """Test the search command with legendary filter."""
        with patch('sys.argv', ['localdex', 'search', '--legendary']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Mewtwo"
                    mock_pokemon.is_legendary = True
                    mock_instance.search_pokemon.return_value = [mock_pokemon]
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Mewtwo" in output
                    mock_instance.search_pokemon.assert_called_with(is_legendary=True)
    
    def test_move_command(self):
        """Test the move command."""
        with patch('sys.argv', ['localdex', 'move', 'Thunderbolt']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_move = MagicMock()
                    mock_move.name = "Thunderbolt"
                    mock_move.type = "Electric"
                    mock_move.category = "Special"
                    mock_move.base_power = 90
                    mock_instance.get_move.return_value = mock_move
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Thunderbolt" in output
                    assert "Electric" in output
                    assert "Special" in output
    
    def test_ability_command(self):
        """Test the ability command."""
        with patch('sys.argv', ['localdex', 'ability', 'Lightning Rod']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_ability = MagicMock()
                    mock_ability.name = "Lightning Rod"
                    mock_ability.description = "Draws in all Electric-type moves"
                    mock_instance.get_ability.return_value = mock_ability
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Lightning Rod" in output
                    assert "Electric-type" in output
    
    def test_list_pokemon_command(self):
        """Test the list-pokemon command."""
        with patch('sys.argv', ['localdex', 'list-pokemon', '--generation', '1']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_pokemon = MagicMock()
                    mock_pokemon.name = "Pikachu"
                    mock_pokemon.generation = 1
                    mock_instance.search_pokemon.return_value = [mock_pokemon]
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Pikachu" in output
                    mock_instance.search_pokemon.assert_called_with(generation=1)
    
    def test_list_moves_command(self):
        """Test the list-moves command."""
        with patch('sys.argv', ['localdex', 'list-moves', '--type', 'Electric']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance
                    mock_instance = MagicMock()
                    mock_move = MagicMock()
                    mock_move.name = "Thunderbolt"
                    mock_move.type = "Electric"
                    mock_instance.get_all_moves.return_value = [mock_move]
                    mock_dex.return_value = mock_instance
                    
                    main()
                    
                    output = fake_out.getvalue()
                    assert "Thunderbolt" in output
    
    def test_help_command(self):
        """Test the help command."""
        with patch('sys.argv', ['localdex', '--help']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                try:
                    main()
                except SystemExit:
                    pass
                
                output = fake_out.getvalue()
                assert "usage:" in output
                assert "commands:" in output
    
    def test_invalid_command(self):
        """Test handling of invalid commands."""
        with patch('sys.argv', ['localdex', 'invalid-command']):
            with patch('sys.stderr', new=StringIO()) as fake_err:
                try:
                    main()
                except SystemExit:
                    pass
                
                output = fake_err.getvalue()
                assert "error:" in output.lower()
    
    def test_pokemon_not_found(self):
        """Test handling of non-existent Pokemon."""
        with patch('sys.argv', ['localdex', 'pokemon', 'NonExistentPokemon']):
            with patch('sys.stderr', new=StringIO()) as fake_err:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance to raise an exception
                    mock_instance = MagicMock()
                    from localdex.exceptions import PokemonNotFoundError
                    mock_instance.get_pokemon.side_effect = PokemonNotFoundError("NonExistentPokemon")
                    mock_dex.return_value = mock_instance
                    
                    try:
                        main()
                    except SystemExit:
                        pass
                    
                    output = fake_err.getvalue()
                    assert "error:" in output.lower() or "not found" in output.lower()
    
    def test_move_not_found(self):
        """Test handling of non-existent moves."""
        with patch('sys.argv', ['localdex', 'move', 'NonExistentMove']):
            with patch('sys.stderr', new=StringIO()) as fake_err:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance to raise an exception
                    mock_instance = MagicMock()
                    from localdex.exceptions import MoveNotFoundError
                    mock_instance.get_move.side_effect = MoveNotFoundError("NonExistentMove")
                    mock_dex.return_value = mock_instance
                    
                    try:
                        main()
                    except SystemExit:
                        pass
                    
                    output = fake_err.getvalue()
                    assert "error:" in output.lower() or "not found" in output.lower()
    
    def test_ability_not_found(self):
        """Test handling of non-existent abilities."""
        with patch('sys.argv', ['localdex', 'ability', 'NonExistentAbility']):
            with patch('sys.stderr', new=StringIO()) as fake_err:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance to raise an exception
                    mock_instance = MagicMock()
                    from localdex.exceptions import AbilityNotFoundError
                    mock_instance.get_ability.side_effect = AbilityNotFoundError("NonExistentAbility")
                    mock_dex.return_value = mock_instance
                    
                    try:
                        main()
                    except SystemExit:
                        pass
                    
                    output = fake_err.getvalue()
                    assert "error:" in output.lower() or "not found" in output.lower()
    
    def test_item_not_found(self):
        """Test handling of non-existent items."""
        with patch('sys.argv', ['localdex', 'item', 'NonExistentItem']):
            with patch('sys.stderr', new=StringIO()) as fake_err:
                with patch('localdex.LocalDex') as mock_dex:
                    # Mock the LocalDex instance to raise an exception
                    mock_instance = MagicMock()
                    from localdex.exceptions import ItemNotFoundError
                    mock_instance.get_item.side_effect = ItemNotFoundError("NonExistentItem")
                    mock_dex.return_value = mock_instance
                    
                    try:
                        main()
                    except SystemExit:
                        pass
                    
                    output = fake_err.getvalue()
                    assert "error:" in output.lower() or "not found" in output.lower() 