"""
Password Generator - Core Generator Module
Author: RIFINOO
License: MIT License

Modular password generation engine with security features.
"""

import secrets
import string
import math
from typing import Optional, Dict, Any


class PasswordGenerator:
    """Professional password generator with security features."""
    
    def __init__(self) -> None:
        """Initialize the password generator."""
        self.uppercase: str = string.ascii_uppercase
        self.lowercase: str = string.ascii_lowercase
        self.numbers: str = string.digits
        self.special: str = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def generate_password(
        self,
        length: int = 16,
        include_uppercase: bool = True,
        include_lowercase: bool = True,
        include_numbers: bool = True,
        include_special: bool = True
    ) -> Optional[str]:
        """
        Generate a cryptographically strong password.
        
        Args:
            length: Desired password length (minimum 4)
            include_uppercase: Include uppercase letters
            include_lowercase: Include lowercase letters
            include_numbers: Include numbers
            include_special: Include special characters
        
        Returns:
            Generated password or None if invalid parameters
        """
        if length < 4:
            return None
        
        # Build character set based on user preferences
        charset: str = ""
        if include_uppercase:
            charset += self.uppercase
        if include_lowercase:
            charset += self.lowercase
        if include_numbers:
            charset += self.numbers
        if include_special:
            charset += self.special
        
        if not charset:
            return None
        
        # Generate password using secrets module
        password: str = ''.join(secrets.choice(charset) for _ in range(length))
        
        # Ensure at least one character from each selected type is included
        password = self._ensure_character_types(
            password, length, include_uppercase, include_lowercase,
            include_numbers, include_special, charset
        )
        
        return password
    
    def _ensure_character_types(
        self,
        password: str,
        length: int,
        include_uppercase: bool,
        include_lowercase: bool,
        include_numbers: bool,
        include_special: bool,
        charset: str
    ) -> str:
        """
        Ensure password contains at least one character from each enabled type.
        
        Args:
            password: Generated password
            length: Password length
            include_uppercase: Whether uppercase is enabled
            include_lowercase: Whether lowercase is enabled
            include_numbers: Whether numbers are enabled
            include_special: Whether special chars are enabled
            charset: Full character set
        
        Returns:
            Password with guaranteed character types
        """
        password_list: list = list(password)
        required_chars: list = []
        
        if include_uppercase:
            required_chars.append(secrets.choice(self.uppercase))
        if include_lowercase:
            required_chars.append(secrets.choice(self.lowercase))
        if include_numbers:
            required_chars.append(secrets.choice(self.numbers))
        if include_special:
            required_chars.append(secrets.choice(self.special))
        
        # Replace random positions with required characters
        for i, char in enumerate(required_chars):
            if i < len(password_list):
                password_list[i] = char
        
        # Shuffle the password to avoid predictable patterns
        for i in range(len(password_list) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            password_list[i], password_list[j] = password_list[j], password_list[i]
        
        return ''.join(password_list)
    
    def calculate_entropy(self, password: str) -> float:
        """
        Calculate password entropy in bits.
        
        Args:
            password: Password to analyze
        
        Returns:
            Entropy in bits
        """
        if not password:
            return 0.0
        
        # Determine character set size
        charset_size: int = 0
        if any(c in self.uppercase for c in password):
            charset_size += len(self.uppercase)
        if any(c in self.lowercase for c in password):
            charset_size += len(self.lowercase)
        if any(c in self.numbers for c in password):
            charset_size += len(self.numbers)
        if any(c in self.special for c in password):
            charset_size += len(self.special)
        
        if charset_size == 0:
            return 0.0
        
        # Entropy = log2(charset_size^length)
        entropy: float = len(password) * math.log2(charset_size)
        return round(entropy, 2)
    
    def get_strength_meter(self, password: str) -> Dict[str, Any]:
        """
        Evaluate password strength and return strength meter data.
        
        Args:
            password: Password to evaluate
        
        Returns:
            Dictionary with strength analysis
        """
        if not password:
            return {
                'strength': 'Very Weak',
                'score': 0,
                'entropy': 0.0,
                'level': 0
            }
        
        entropy: float = self.calculate_entropy(password)
        score: int = 0
        
        # Length scoring
        if len(password) >= 20:
            score += 3
        elif len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        
        # Character variety scoring
        has_upper: bool = any(c.isupper() for c in password)
        has_lower: bool = any(c.islower() for c in password)
        has_digit: bool = any(c.isdigit() for c in password)
        has_special: bool = any(c in self.special for c in password)
        
        char_types: int = sum([has_upper, has_lower, has_digit, has_special])
        score += char_types - 1  # 0-3 points based on variety
        
        # Entropy scoring
        if entropy >= 80:
            score += 2
        elif entropy >= 60:
            score += 1
        
        # Determine strength level (0-5 for meter display)
        if score >= 8:
            strength: str = "Very Strong"
            level: int = 5
        elif score >= 6:
            strength = "Strong"
            level = 4
        elif score >= 4:
            strength = "Moderate"
            level = 3
        elif score >= 2:
            strength = "Weak"
            level = 2
        else:
            strength = "Very Weak"
            level = 1
        
        return {
            'strength': strength,
            'score': score,
            'entropy': entropy,
            'length': len(password),
            'level': level,
            'has_upper': has_upper,
            'has_lower': has_lower,
            'has_digit': has_digit,
            'has_special': has_special
        }
    
    def check_strength(self, password: str) -> Dict[str, Any]:
        """
        Evaluate password strength with detailed feedback.
        
        This method provides compatibility with the original password_generator module.
        
        Args:
            password: Password to evaluate
        
        Returns:
            Dictionary with strength analysis including feedback list
        """
        if not password:
            return {
                'strength': 'Very Weak',
                'score': 0,
                'entropy': 0.0,
                'length': 0,
                'feedback': ['Password is empty']
            }
        
        score: int = 0
        feedback: list = []
        
        # Length checks
        if len(password) >= 12:
            score += 2
            feedback.append("✓ Good length (12+ characters)")
        elif len(password) >= 8:
            score += 1
            feedback.append("⚠ Moderate length (8-11 characters)")
        else:
            feedback.append("✗ Too short (less than 8 characters)")
        
        # Character variety checks
        has_upper: bool = any(c.isupper() for c in password)
        has_lower: bool = any(c.islower() for c in password)
        has_digit: bool = any(c.isdigit() for c in password)
        has_special: bool = any(c in self.special for c in password)
        
        char_types: int = sum([has_upper, has_lower, has_digit, has_special])
        
        if char_types == 4:
            score += 2
            feedback.append("✓ Contains all character types")
        elif char_types == 3:
            score += 1
            feedback.append("⚠ Contains 3 character types")
        else:
            feedback.append("✗ Limited character variety")
        
        # Specific checks
        if has_upper:
            feedback.append("✓ Contains uppercase letters")
        if has_lower:
            feedback.append("✓ Contains lowercase letters")
        if has_digit:
            feedback.append("✓ Contains numbers")
        if has_special:
            feedback.append("✓ Contains special characters")
        
        # Entropy check
        entropy: float = self.calculate_entropy(password)
        if entropy >= 80:
            score += 2
            feedback.append(f"✓ Excellent entropy ({entropy} bits)")
        elif entropy >= 60:
            score += 1
            feedback.append(f"⚠ Good entropy ({entropy} bits)")
        else:
            feedback.append(f"✗ Low entropy ({entropy} bits)")
        
        # Determine strength level
        if score >= 6:
            strength: str = "Very Strong"
        elif score >= 4:
            strength = "Strong"
        elif score >= 2:
            strength = "Moderate"
        elif score >= 1:
            strength = "Weak"
        else:
            strength = "Very Weak"
        
        return {
            'strength': strength,
            'score': score,
            'entropy': entropy,
            'length': len(password),
            'feedback': feedback
        }