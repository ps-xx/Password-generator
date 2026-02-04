"""
Interactive CLI Password Generator
Author: RIFINOO
License: MIT License

This is the main entry point for the interactive CLI version of the password generator.
It provides a beautiful menu-driven interface with Rich library for terminal styling
and Questionary for interactive navigation.

Role in System:
- Main entry point: Run with `python main.py`
- Uses: generator.py for core password generation
- Features: ASCII art header, interactive menus, visual strength meter, settings management
- Dependencies: Rich, Questionary, pyfiglet, pyperclip
"""

import questionary
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.text import Text
from typing import Dict, Optional, Any
import pyperclip
import sys
import pyfiglet

from generator import PasswordGenerator


class InteractivePasswordGenerator:
    """Interactive CLI password generator with Rich UI."""
    
    def __init__(self) -> None:
        """Initialize the interactive generator."""
        self.console: Console = Console()
        self.generator: PasswordGenerator = PasswordGenerator()
        self.settings: Dict[str, Any] = {
            'length': 16,
            'uppercase': True,
            'lowercase': True,
            'numbers': True,
            'special': True,
            'auto_copy': False
        }
    
    def display_banner(self) -> None:
        """Display the application banner with ASCII art."""
        # Generate ASCII art for main title
        try:
            fig = pyfiglet.Figlet(font='slant')
            ascii_title = fig.renderText('Password generator')
        except Exception:
            # Fallback if font not available
            try:
                fig = pyfiglet.Figlet(font='block')
                ascii_title = fig.renderText('Password generator')
            except Exception:
                # Ultimate fallback
                ascii_title = "Password Generator\n"
        
        # Generate ASCII art for author name
        try:
            fig_small = pyfiglet.Figlet(font='small')
            ascii_author = fig_small.renderText('Pablo.ejs')
        except Exception:
            ascii_author = "Pablo.ejs\n"
        
        # Create gradient text for main title using Rich
        title_lines = ascii_title.split('\n')
        gradient_title = Text()
        
        # Neon gradient colors: cyan -> bright_cyan -> blue -> bright_blue -> magenta -> bright_magenta
        # Cycling through colors for a vibrant gradient effect
        neon_colors = [
            'bright_cyan', 'cyan', 'bright_blue', 'blue', 
            'bright_magenta', 'magenta', 'bright_cyan', 'cyan'
        ]
        
        for i, line in enumerate(title_lines):
            if line.strip():  # Skip empty lines
                # Create gradient effect per line with neon colors
                color_index = i % len(neon_colors)
                gradient_title.append(line, style=f"bold {neon_colors[color_index]}")
                gradient_title.append("\n")
        
        # Create styled author name with subtle glow effect
        author_lines = ascii_author.split('\n')
        author_text = Text()
        for line in author_lines:
            if line.strip():
                # Use yellow/gold for author name with italic style
                author_text.append(line, style="italic bright_yellow")
                author_text.append("\n")
        
        # Combine title and author
        full_banner = Text()
        full_banner.append(gradient_title)
        full_banner.append(author_text)
        full_banner.append("\n", style="white")
        full_banner.append("Secure • Professional • Beautiful", style="italic dim white")
        
        # Display in a panel with bright border
        self.console.print(Panel(full_banner, border_style="bright_cyan", padding=(1, 2)))
        self.console.print()
    
    def main_menu(self) -> str:
        """
        Display the main menu and get user selection.
        
        Returns:
            Selected menu option
        """
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                questionary.Choice("🔑 Generate Password", "generate"),
                questionary.Choice("⚙️  Settings", "settings"),
                questionary.Choice("ℹ️  About", "about"),
                questionary.Choice("❌ Exit", "exit")
            ],
            use_arrow_keys=True,
            use_jk_keys=True,
            style=questionary.Style([
                ('question', 'fg:#673ab7 bold'),
                ('selected', 'fg:#ffffff bg:#673ab7'),
                ('pointer', 'fg:#673ab7 bold'),
            ])
        ).ask()
        
        return choice or "exit"
    
    def settings_menu(self) -> None:
        """Display and handle settings menu."""
        while True:
            self.console.print("\n[bold cyan]⚙️  Settings[/bold cyan]\n")
            
            # Display current settings
            settings_table = Table(show_header=True, header_style="bold magenta")
            settings_table.add_column("Setting", style="cyan")
            settings_table.add_column("Current Value", style="green")
            
            settings_table.add_row("Password Length", str(self.settings['length']))
            settings_table.add_row("Uppercase Letters", "✓" if self.settings['uppercase'] else "✗")
            settings_table.add_row("Lowercase Letters", "✓" if self.settings['lowercase'] else "✗")
            settings_table.add_row("Numbers", "✓" if self.settings['numbers'] else "✗")
            settings_table.add_row("Special Characters", "✓" if self.settings['special'] else "✗")
            settings_table.add_row("Auto Copy to Clipboard", "✓" if self.settings['auto_copy'] else "✗")
            
            self.console.print(settings_table)
            self.console.print()
            
            choice = questionary.select(
                "Select a setting to change:",
                choices=[
                    questionary.Choice("📏 Change Password Length", "length"),
                    questionary.Choice("🔤 Toggle Uppercase Letters", "uppercase"),
                    questionary.Choice("🔡 Toggle Lowercase Letters", "lowercase"),
                    questionary.Choice("🔢 Toggle Numbers", "numbers"),
                    questionary.Choice("🔣 Toggle Special Characters", "special"),
                    questionary.Choice("📋 Toggle Auto Copy to Clipboard", "auto_copy"),
                    questionary.Choice("⬅️  Back to Main Menu", "back")
                ],
                use_arrow_keys=True,
                style=questionary.Style([
                    ('question', 'fg:#673ab7 bold'),
                    ('selected', 'fg:#ffffff bg:#673ab7'),
                    ('pointer', 'fg:#673ab7 bold'),
                ])
            ).ask()
            
            if choice == "back":
                break
            elif choice == "length":
                self._change_length()
            elif choice == "uppercase":
                self.settings['uppercase'] = not self.settings['uppercase']
            elif choice == "lowercase":
                self.settings['lowercase'] = not self.settings['lowercase']
            elif choice == "numbers":
                self.settings['numbers'] = not self.settings['numbers']
            elif choice == "special":
                self.settings['special'] = not self.settings['special']
            elif choice == "auto_copy":
                self.settings['auto_copy'] = not self.settings['auto_copy']
            
            # Validate at least one character type is enabled
            if not any([
                self.settings['uppercase'],
                self.settings['lowercase'],
                self.settings['numbers'],
                self.settings['special']
            ]):
                self.console.print("\n[bold red]⚠️  Warning: At least one character type must be enabled![/bold red]")
                self.console.print("[yellow]Re-enabling all character types...[/yellow]\n")
                self.settings['uppercase'] = True
                self.settings['lowercase'] = True
                self.settings['numbers'] = True
                self.settings['special'] = True
    
    def _change_length(self) -> None:
        """Change password length setting."""
        length = questionary.text(
            "Enter password length (4-128):",
            default=str(self.settings['length']),
            validate=lambda x: x.isdigit() and 4 <= int(x) <= 128
        ).ask()
        
        if length:
            self.settings['length'] = int(length)
    
    def generate_password(self) -> None:
        """Generate and display a password."""
        self.console.print("\n[bold green]Generating password...[/bold green]\n")
        
        # Show spinner while generating
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:
            task = progress.add_task("Creating secure password...", total=None)
            
            password: Optional[str] = self.generator.generate_password(
                length=self.settings['length'],
                include_uppercase=self.settings['uppercase'],
                include_lowercase=self.settings['lowercase'],
                include_numbers=self.settings['numbers'],
                include_special=self.settings['special']
            )
        
        if not password:
            self.console.print("[bold red]❌ Error: Failed to generate password![/bold red]")
            self.console.print("[yellow]Please check your settings.[/yellow]\n")
            return
        
        # Get strength analysis
        strength_data: Dict = self.generator.get_strength_meter(password)
        
        # Display password in a beautiful panel
        password_panel = Panel(
            f"[bold white]{password}[/bold white]",
            title="[bold green]Generated Password[/bold green]",
            border_style="green",
            padding=(1, 2)
        )
        self.console.print(password_panel)
        self.console.print()
        
        # Display strength meter
        self._display_strength_meter(strength_data)
        
        # Copy to clipboard
        if self.settings['auto_copy']:
            try:
                pyperclip.copy(password)
                self.console.print("[bold green]✓ Password copied to clipboard automatically![/bold green]\n")
            except Exception as e:
                self.console.print(f"[bold red]⚠️  Failed to copy to clipboard: {e}[/bold red]\n")
        else:
            # Ask if user wants to copy
            copy_choice = questionary.confirm(
                "Copy password to clipboard?",
                default=True
            ).ask()
            
            if copy_choice:
                try:
                    pyperclip.copy(password)
                    self.console.print("[bold green]✓ Password copied to clipboard![/bold green]\n")
                except Exception as e:
                    self.console.print(f"[bold red]⚠️  Failed to copy to clipboard: {e}[/bold red]\n")
        
        # Ask if user wants to generate another
        another = questionary.confirm(
            "Generate another password?",
            default=False
        ).ask()
        
        if another:
            self.generate_password()
    
    def _display_strength_meter(self, strength_data: Dict) -> None:
        """Display password strength meter with Rich."""
        # Create strength meter visualization
        level: int = strength_data['level']
        strength: str = strength_data['strength']
        entropy: float = strength_data['entropy']
        
        # Color based on strength
        if level >= 4:
            color = "green"
        elif level >= 3:
            color = "yellow"
        else:
            color = "red"
        
        # Create meter bar
        meter_bar = "█" * level + "░" * (5 - level)
        
        # Create table for strength info
        strength_table = Table(show_header=False, box=None, padding=(0, 2))
        strength_table.add_column("Label", style="cyan", width=20)
        strength_table.add_column("Value", style=color, width=30)
        
        strength_table.add_row("Strength", f"[bold {color}]{strength}[/bold {color}]")
        strength_table.add_row("Meter", f"[{color}]{meter_bar}[/{color}]")
        strength_table.add_row("Entropy", f"{entropy} bits")
        strength_table.add_row("Length", f"{strength_data['length']} characters")
        
        # Character type indicators
        char_types = []
        if strength_data['has_upper']:
            char_types.append("[green]✓[/green] Uppercase")
        else:
            char_types.append("[red]✗[/red] Uppercase")
        if strength_data['has_lower']:
            char_types.append("[green]✓[/green] Lowercase")
        else:
            char_types.append("[red]✗[/red] Lowercase")
        if strength_data['has_digit']:
            char_types.append("[green]✓[/green] Numbers")
        else:
            char_types.append("[red]✗[/red] Numbers")
        if strength_data['has_special']:
            char_types.append("[green]✓[/green] Special")
        else:
            char_types.append("[red]✗[/red] Special")
        
        strength_table.add_row("Character Types", " | ".join(char_types))
        
        strength_panel = Panel(
            strength_table,
            title="[bold cyan]Password Strength Analysis[/bold cyan]",
            border_style="cyan",
            padding=(1, 1)
        )
        
        self.console.print(strength_panel)
        self.console.print()
    
    def display_about(self) -> None:
        """Display about information."""
        about_text = """
[bold cyan]Interactive Password Generator[/bold cyan]

[bold]Author:[/bold] RIFINOO
[bold]License:[/bold] MIT License

[bold]Features:[/bold]
  • Cryptographically secure password generation
  • Interactive menu-driven interface
  • Real-time strength analysis
  • Entropy calculation
  • Clipboard integration
  • Beautiful terminal UI with Rich

[bold]Security:[/bold]
  • Uses Python's [bold]secrets[/bold] module (not random)
  • Guarantees character type inclusion
  • No password logging or storage

[bold]Version:[/bold] 1.0.0
        """
        
        self.console.print(Panel(about_text, title="[bold blue]About[/bold blue]", border_style="blue"))
        self.console.print()
    
    def run(self) -> None:
        """Run the interactive application."""
        self.console.clear()
        self.display_banner()
        
        while True:
            choice = self.main_menu()
            
            if choice == "generate":
                self.generate_password()
            elif choice == "settings":
                self.settings_menu()
            elif choice == "about":
                self.display_about()
            elif choice == "exit":
                self.console.print("\n[bold yellow]👋 Thank you for using Interactive Password Generator![/bold yellow]\n")
                sys.exit(0)


def main() -> None:
    """Main entry point."""
    try:
        app = InteractivePasswordGenerator()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        console = Console()
        console.print(f"[bold red]Error: {e}[/bold red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
