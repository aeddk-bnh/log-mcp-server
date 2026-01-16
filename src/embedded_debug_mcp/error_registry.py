"""
Error Registry Module

This module loads and manages error code definitions from YAML configuration.
"""

import yaml
from dataclasses import dataclass
from typing import Optional
from pathlib import Path


@dataclass
class ErrorInfo:
    """Error code information structure"""
    code: str
    description: str
    error_type: str
    severity: str  # "info" | "warning" | "error" | "critical"


class ErrorRegistry:
    """
    Manages error code definitions and provides lookup capabilities.
    """
    
    def __init__(self, config_path: str):
        """
        Initialize error registry by loading error codes from YAML file.
        
        Args:
            config_path: Path to YAML configuration file
            
        Raises:
            FileNotFoundError: If config file does not exist
            yaml.YAMLError: If YAML parsing fails
        """
        self._errors: dict[str, ErrorInfo] = {}
        self._load_errors(config_path)
    
    def _load_errors(self, config_path: str) -> None:
        """
        Load and parse YAML file, populate internal error code dictionary.
        
        Args:
            config_path: Path to YAML configuration file
            
        Raises:
            FileNotFoundError: If config file does not exist
            yaml.YAMLError: If YAML parsing fails
        """
        path = Path(config_path)
        if not path.exists():
            raise FileNotFoundError(f"Error config file not found: {config_path}")
        
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise yaml.YAMLError(f"Failed to parse YAML file {config_path}: {e}")
        
        if not data or 'errors' not in data:
            raise ValueError(f"Invalid error config format: missing 'errors' key in {config_path}")
        
        for error_entry in data['errors']:
            error_info = ErrorInfo(
                code=error_entry['code'],
                description=error_entry['description'],
                error_type=error_entry['type'],
                severity=error_entry['severity']
            )
            self._errors[error_info.code] = error_info
    
    def get_error(self, code: str) -> Optional[ErrorInfo]:
        """
        Get error information by error code.
        
        Args:
            code: Error code string (e.g., "E_B01")
            
        Returns:
            ErrorInfo if found, None otherwise
        """
        return self._errors.get(code)
    
    def get_all(self) -> dict[str, ErrorInfo]:
        """
        Get all error codes.
        
        Returns:
            Dictionary mapping error codes to ErrorInfo (copy to prevent external modification)
        """
        return self._errors.copy()
    
    def get_by_type(self, error_type: str) -> list[ErrorInfo]:
        """
        Get all errors of a specific type.
        
        Args:
            error_type: Error type (e.g., "HW", "NETWORK")
            
        Returns:
            List of ErrorInfo for the specified type
        """
        return [
            error_info
            for error_info in self._errors.values()
            if error_info.error_type == error_type
        ]
