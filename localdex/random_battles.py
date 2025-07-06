"""
Random Battle Sets functionality for LocalDex.

This module provides functionality to download and parse Pokemon Showdown's
random battle sets from different generations and formats.
"""

import json
import os
import tempfile
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
from urllib.request import urlopen
import zipfile
import subprocess
import sys

from .exceptions import DataLoadError


class RandomBattleSets:
    """
    Handles downloading and parsing Pokemon Showdown random battle sets.
    
    This class provides methods to download random battle data from the
    Pokemon Showdown repository and parse it into a usable format.
    """
    
    def __init__(self, cache_dir: Optional[str] = None):
        """
        Initialize the RandomBattleSets handler.
        
        Args:
            cache_dir: Directory to cache downloaded data. If None, uses temp directory.
        """
        self.cache_dir = cache_dir or os.path.join(tempfile.gettempdir(), "localdex_random_battles")
        self.showdown_repo_path = os.path.join(self.cache_dir, "pokemon-showdown")
        
        # Ensure cache directory exists
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # Cache for loaded data
        self._gen9_sets_cache: Optional[Dict[str, Any]] = None
        self._gen8_data_cache: Optional[Dict[str, Any]] = None
        self._gen9_factory_cache: Optional[Dict[str, Any]] = None
        self._gen8_factory_cache: Optional[Dict[str, Any]] = None
    
    def download_showdown_data(self, force_refresh: bool = False) -> str:
        """
        Download the Pokemon Showdown repository data.
        
        Args:
            force_refresh: If True, re-download even if already cached
            
        Returns:
            Path to the downloaded repository
            
        Raises:
            DataLoadError: If download fails
        """
        if os.path.exists(self.showdown_repo_path) and not force_refresh:
            return self.showdown_repo_path
        
        try:
            # Remove existing directory if it exists
            if os.path.exists(self.showdown_repo_path):
                shutil.rmtree(self.showdown_repo_path)
            
            # Clone the repository
            print("Downloading Pokemon Showdown data...")
            subprocess.run([
                "git", "clone", "https://github.com/smogon/pokemon-showdown.git",
                self.showdown_repo_path
            ], check=True, capture_output=True)
            
            print("Pokemon Showdown data downloaded successfully!")
            return self.showdown_repo_path
            
        except subprocess.CalledProcessError as e:
            raise DataLoadError(f"Failed to download Pokemon Showdown data: {e}")
        except Exception as e:
            raise DataLoadError(f"Unexpected error downloading data: {e}")
    
    def get_gen9_sets(self, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Get Generation 9 random battle sets.
        
        Args:
            force_refresh: If True, re-download data
            
        Returns:
            Dictionary containing Gen 9 random battle sets
        """
        if self._gen9_sets_cache is not None and not force_refresh:
            return self._gen9_sets_cache
        
        try:
            self.download_showdown_data(force_refresh)
            sets_path = os.path.join(self.showdown_repo_path, "data", "random-battles", "gen9", "sets.json")
            
            with open(sets_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self._gen9_sets_cache = data
            return data
            
        except Exception as e:
            raise DataLoadError(f"Failed to load Gen 9 sets: {e}")
    
    def get_gen8_data(self, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Get Generation 8 random battle data.
        
        Args:
            force_refresh: If True, re-download data
            
        Returns:
            Dictionary containing Gen 8 random battle data
        """
        if self._gen8_data_cache is not None and not force_refresh:
            return self._gen8_data_cache
        
        try:
            self.download_showdown_data(force_refresh)
            data_path = os.path.join(self.showdown_repo_path, "data", "random-battles", "gen8", "data.json")
            
            with open(data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self._gen8_data_cache = data
            return data
            
        except Exception as e:
            raise DataLoadError(f"Failed to load Gen 8 data: {e}")
    
    def get_gen9_factory_sets(self, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Get Generation 9 factory sets.
        
        Args:
            force_refresh: If True, re-download data
            
        Returns:
            Dictionary containing Gen 9 factory sets
        """
        if self._gen9_factory_cache is not None and not force_refresh:
            return self._gen9_factory_cache
        
        try:
            self.download_showdown_data(force_refresh)
            sets_path = os.path.join(self.showdown_repo_path, "data", "random-battles", "gen9", "factory-sets.json")
            
            with open(sets_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self._gen9_factory_cache = data
            return data
            
        except Exception as e:
            raise DataLoadError(f"Failed to load Gen 9 factory sets: {e}")
    
    def get_gen8_factory_sets(self, force_refresh: bool = False) -> Dict[str, Any]:
        """
        Get Generation 8 factory sets.
        
        Args:
            force_refresh: If True, re-download data
            
        Returns:
            Dictionary containing Gen 8 factory sets
        """
        if self._gen8_factory_cache is not None and not force_refresh:
            return self._gen8_factory_cache
        
        try:
            self.download_showdown_data(force_refresh)
            sets_path = os.path.join(self.showdown_repo_path, "data", "random-battles", "gen8", "factory-sets.json")
            
            with open(sets_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self._gen8_factory_cache = data
            return data
            
        except Exception as e:
            raise DataLoadError(f"Failed to load Gen 8 factory sets: {e}")
    
    def get_pokemon_gen9_sets(self, pokemon_name: str, force_refresh: bool = False) -> Optional[Dict[str, Any]]:
        """
        Get Generation 9 random battle sets for a specific Pokemon.
        
        Args:
            pokemon_name: Name of the Pokemon (case-insensitive)
            force_refresh: If True, re-download data
            
        Returns:
            Pokemon's Gen 9 sets or None if not found
        """
        data = self.get_gen9_sets(force_refresh)
        return data.get(pokemon_name.lower())
    
    def get_pokemon_gen8_data(self, pokemon_name: str, force_refresh: bool = False) -> Optional[Dict[str, Any]]:
        """
        Get Generation 8 random battle data for a specific Pokemon.
        
        Args:
            pokemon_name: Name of the Pokemon (case-insensitive)
            force_refresh: If True, re-download data
            
        Returns:
            Pokemon's Gen 8 data or None if not found
        """
        data = self.get_gen8_data(force_refresh)
        return data.get(pokemon_name.lower())
    
    def search_pokemon_by_move(self, move_name: str, generation: int = 9, force_refresh: bool = False) -> List[str]:
        """
        Search for Pokemon that have a specific move in their random battle sets.
        
        Args:
            move_name: Name of the move to search for (case-insensitive)
            generation: Generation to search in (8 or 9)
            force_refresh: If True, re-download data
            
        Returns:
            List of Pokemon names that have the move
        """
        move_name_lower = move_name.lower()
        results = []
        
        if generation == 9:
            data = self.get_gen9_sets(force_refresh)
            for pokemon_name, pokemon_data in data.items():
                if 'sets' in pokemon_data:
                    for set_data in pokemon_data['sets']:
                        if 'movepool' in set_data:
                            if any(move.lower() == move_name_lower for move in set_data['movepool']):
                                results.append(pokemon_name)
                                break
        elif generation == 8:
            data = self.get_gen8_data(force_refresh)
            for pokemon_name, pokemon_data in data.items():
                if 'moves' in pokemon_data:
                    if any(move.lower() == move_name_lower for move in pokemon_data['moves']):
                        results.append(pokemon_name)
        
        return results
    
    def search_pokemon_by_ability(self, ability_name: str, generation: int = 9, force_refresh: bool = False) -> List[str]:
        """
        Search for Pokemon that have a specific ability in their random battle sets.
        
        Args:
            ability_name: Name of the ability to search for (case-insensitive)
            generation: Generation to search in (8 or 9)
            force_refresh: If True, re-download data
            
        Returns:
            List of Pokemon names that have the ability
        """
        ability_name_lower = ability_name.lower()
        results = []
        
        if generation == 9:
            data = self.get_gen9_sets(force_refresh)
            for pokemon_name, pokemon_data in data.items():
                if 'sets' in pokemon_data:
                    for set_data in pokemon_data['sets']:
                        if 'abilities' in set_data:
                            if any(ability.lower() == ability_name_lower for ability in set_data['abilities']):
                                results.append(pokemon_name)
                                break
        
        return results
    
    def get_available_generations(self) -> List[int]:
        """
        Get list of available generations in the downloaded data.
        
        Returns:
            List of generation numbers
        """
        try:
            self.download_showdown_data()
            gen_dirs = []
            random_battles_path = os.path.join(self.showdown_repo_path, "data", "random-battles")
            
            for item in os.listdir(random_battles_path):
                if item.startswith("gen") and os.path.isdir(os.path.join(random_battles_path, item)):
                    try:
                        gen_num = int(item[3:])
                        gen_dirs.append(gen_num)
                    except ValueError:
                        continue
            
            return sorted(gen_dirs)
            
        except Exception:
            return [8, 9]  # Fallback to known generations
    
    def get_generation_formats(self, generation: int) -> List[str]:
        """
        Get available formats for a specific generation.
        
        Args:
            generation: Generation number
            
        Returns:
            List of available format names
        """
        try:
            self.download_showdown_data()
            gen_path = os.path.join(self.showdown_repo_path, "data", "random-battles", f"gen{generation}")
            
            if not os.path.exists(gen_path):
                return []
            
            formats = []
            for item in os.listdir(gen_path):
                if item.endswith('.json'):
                    format_name = item.replace('.json', '')
                    formats.append(format_name)
            
            return formats
            
        except Exception:
            return []
    
    def clear_cache(self) -> None:
        """Clear all cached data."""
        self._gen9_sets_cache = None
        self._gen8_data_cache = None
        self._gen9_factory_cache = None
        self._gen8_factory_cache = None
    
    def cleanup_downloads(self) -> None:
        """Remove downloaded Pokemon Showdown repository."""
        if os.path.exists(self.showdown_repo_path):
            shutil.rmtree(self.showdown_repo_path)
        self.clear_cache() 