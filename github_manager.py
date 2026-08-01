#!/usr/bin/env python3
"""
GitHub integration for Agent Squad
Handles authentication and common git operations
"""

import os
import subprocess
from pathlib import Path
from typing import Optional, Tuple

class GitHubManager:
    """Manages GitHub authentication and operations"""
    
    def __init__(self):
        self.token_path = Path.home() / ".github_token"
        self.token = self._load_token()
    
    def _load_token(self) -> Optional[str]:
        """Load GitHub token from secure storage"""
        if self.token_path.exists():
            return self.token_path.read_text().strip()
        return None
    
    def configure_git(self, username: str = "Professor", email: str = "professor@agentsquad.local"):
        """Configure git with GitHub token authentication"""
        if not self.token:
            raise ValueError("GitHub token not found. Save it to ~/.github_token")
        
        # Configure git user
        subprocess.run(["git", "config", "--global", "user.name", username], check=True)
        subprocess.run(["git", "config", "--global", "user.email", email], check=True)
        
        # Store credential helper
        subprocess.run(
            ["git", "config", "--global", "credential.helper", "cache"],
            check=True
        )
        
        print(f"✓ Git configured for {username}")
        print("✓ GitHub token loaded (masked)")
    
    def get_authenticated_url(self, repo_url: str) -> str:
        """Convert repo URL to authenticated version"""
        if not self.token:
            return repo_url
        
        # Convert https://github.com/user/repo.git
        # to https://TOKEN@github.com/user/repo.git
        if repo_url.startswith("https://github.com/"):
            return repo_url.replace(
                "https://github.com/",
                f"https://{self.token}@github.com/"
            )
        return repo_url
    
    def push_to_repo(self, repo_path: Path, repo_url: str, branch: str = "main", 
                    commit_msg: str = "Agent Squad update") -> Tuple[bool, str]:
        """Push changes to GitHub repo"""
        try:
            # Change to repo directory
            original_dir = os.getcwd()
            os.chdir(repo_path)
            
            # Add all changes
            subprocess.run(["git", "add", "."], check=True)
            
            # Commit
            result = subprocess.run(
                ["git", "commit", "-m", commit_msg],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0 and "nothing to commit" not in result.stderr:
                return False, f"Commit failed: {result.stderr}"
            
            # Set remote with auth
            auth_url = self.get_authenticated_url(repo_url)
            subprocess.run(
                ["git", "remote", "set-url", "origin", auth_url],
                check=True
            )
            
            # Push
            result = subprocess.run(
                ["git", "push", "origin", branch],
                capture_output=True,
                text=True
            )
            
            os.chdir(original_dir)
            
            if result.returncode == 0:
                return True, f"Successfully pushed to {branch}"
            else:
                return False, f"Push failed: {result.stderr}"
                
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def clone_repo(self, repo_url: str, target_dir: Path) -> Tuple[bool, str]:
        """Clone a GitHub repository"""
        try:
            auth_url = self.get_authenticated_url(repo_url)
            result = subprocess.run(
                ["git", "clone", auth_url, str(target_dir)],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                return True, f"Cloned to {target_dir}"
            else:
                return False, f"Clone failed: {result.stderr}"
                
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def create_pull_request(self, repo_path: Path, title: str, body: str, 
                          base_branch: str = "main") -> Tuple[bool, str]:
        """Create a pull request using gh CLI if available, or manual approach"""
        # Check if gh CLI is installed
        gh_check = subprocess.run(
            ["which", "gh"],
            capture_output=True
        )
        
        if gh_check.returncode != 0:
            return False, "GitHub CLI (gh) not installed. Install with: sudo apt install gh"
        
        try:
            original_dir = os.getcwd()
            os.chdir(repo_path)
            
            # Create PR
            result = subprocess.run(
                ["gh", "pr", "create", "--title", title, "--body", body, "--base", base_branch],
                capture_output=True,
                text=True,
                env={**os.environ, "GH_TOKEN": self.token}
            )
            
            os.chdir(original_dir)
            
            if result.returncode == 0:
                return True, f"PR created: {result.stdout}"
            else:
                return False, f"PR creation failed: {result.stderr}"
                
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def status(self) -> str:
        """Get GitHub configuration status"""
        if not self.token:
            return "❌ GitHub token not configured"
        
        masked_token = self.token[:10] + "..." + self.token[-5:]
        
        status_lines = [
            "✓ GitHub token configured",
            f"  Token: {masked_token}",
            f"  Token file: {self.token_path}",
            f"  Permissions: {oct(self.token_path.stat().st_mode)[-3:]}"
        ]
        
        # Check gh CLI
        gh_check = subprocess.run(["which", "gh"], capture_output=True)
        if gh_check.returncode == 0:
            status_lines.append("✓ GitHub CLI (gh) available")
        else:
            status_lines.append("⚠ GitHub CLI (gh) not installed")
        
        return "\n".join(status_lines)


# Singleton
_gh_manager = None

def get_github_manager() -> GitHubManager:
    """Get or create GitHub manager"""
    global _gh_manager
    if _gh_manager is None:
        _gh_manager = GitHubManager()
    return _gh_manager


if __name__ == "__main__":
    gh = get_github_manager()
    print(gh.status())
