#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DevCheck Pro - AI Coding Agent Environment Diagnostic & Optimization Engine
轻量级AI编码代理环境智能诊断与优化引擎

A comprehensive CLI tool for diagnosing and optimizing development environments
for AI coding agents like Claude Code, Codex CLI, Gemini CLI, etc.

Author: AI Developer
License: MIT
Version: 1.0.0
"""

import sys
import os
import platform
import subprocess
import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from enum import Enum
import argparse

# Version info
__version__ = "1.0.0"
__author__ = "AI Developer"


class CheckStatus(Enum):
    """Status of environment checks"""
    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"
    INFO = "info"


@dataclass
class CheckResult:
    """Result of a single environment check"""
    category: str
    name: str
    status: CheckStatus
    message: str
    details: Optional[str] = None
    recommendation: Optional[str] = None
    score: int = 0  # 0-100


@dataclass
class SystemInfo:
    """System information"""
    os_name: str
    os_version: str
    architecture: str
    processor: str
    python_version: str
    shell: str
    terminal: str


class Colors:
    """Terminal colors for output"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "[92m"
    YELLOW = "[93m"
    BLUE = "[94m"
    MAGENTA = "[95m"
    CYAN = "[96m"
    WHITE = "[97m"


class DevCheckPro:
    """Main class for DevCheck Pro"""

    def __init__(self):
        self.results: List[CheckResult] = []
        self.system_info: Optional[SystemInfo] = None
        self.total_score = 0
        self.max_score = 0

    def print_banner(self):
        """Print application banner"""
        banner = f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║   🔍 DevCheck Pro - AI Coding Agent Environment Diagnostic      ║
║   轻量级AI编码代理环境智能诊断与优化引擎                          ║
║                                                                  ║
║   Version: {__version__}                                          ║
║   Support: Claude Code | Codex CLI | Gemini CLI | Aider | etc.  ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
        print(banner)

    def gather_system_info(self) -> SystemInfo:
        """Gather basic system information"""
        uname = platform.uname()
        self.system_info = SystemInfo(
            os_name=uname.system,
            os_version=uname.release,
            architecture=uname.machine,
            processor=uname.processor or "Unknown",
            python_version=platform.python_version(),
            shell=os.environ.get("SHELL", "Unknown"),
            terminal=os.environ.get("TERM", "Unknown")
        )
        return self.system_info

    def print_system_info(self):
        """Print system information"""
        info = self.system_info
        print(f"{Colors.BOLD}📋 System Information:{Colors.RESET}")
        print(f"   OS: {info.os_name} {info.os_version} ({info.architecture})")
        print(f"   Python: {info.python_version}")
        print(f"   Shell: {info.shell}")
        print(f"   Terminal: {info.terminal}")
        print()

    def run_command(self, cmd: List[str], shell: bool = False) -> Tuple[int, str, str]:
        """Run a shell command and return exit code, stdout, stderr"""
        try:
            result = subprocess.run(
                cmd,
                shell=shell,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.returncode, result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        except Exception as e:
            return -1, "", str(e)

    def check_python_environment(self) -> List[CheckResult]:
        """Check Python environment configuration"""
        results = []

        # Check Python version
        version = sys.version_info
        if version.major == 3 and version.minor >= 8:
            results.append(CheckResult(
                category="Python",
                name="Python Version",
                status=CheckStatus.PASS,
                message=f"Python {version.major}.{version.minor}.{version.micro} ✓",
                details="Python version is compatible with most AI coding agents",
                score=100
            ))
        else:
            results.append(CheckResult(
                category="Python",
                name="Python Version",
                status=CheckStatus.FAIL,
                message=f"Python {version.major}.{version.minor}.{version.micro} ⚠",
                details="Python version is outdated",
                recommendation="Upgrade to Python 3.8 or higher",
                score=30
            ))

        # Check pip
        pip_cmd = shutil.which("pip") or shutil.which("pip3")
        if pip_cmd:
            code, out, err = self.run_command([pip_cmd, "--version"])
            if code == 0:
                results.append(CheckResult(
                    category="Python",
                    name="pip",
                    status=CheckStatus.PASS,
                    message="pip is installed ✓",
                    details=out.strip(),
                    score=100
                ))
            else:
                results.append(CheckResult(
                    category="Python",
                    name="pip",
                    status=CheckStatus.WARN,
                    message="pip may have issues ⚠",
                    recommendation="Reinstall pip to ensure proper functionality",
                    score=50
                ))
        else:
            results.append(CheckResult(
                category="Python",
                name="pip",
                status=CheckStatus.FAIL,
                message="pip not found ✗",
                recommendation="Install pip: python -m ensurepip --upgrade",
                score=0
            ))

        # Check virtualenv/venv
        try:
            import venv
            results.append(CheckResult(
                category="Python",
                name="venv module",
                status=CheckStatus.PASS,
                message="venv module available ✓",
                score=100
            ))
        except ImportError:
            results.append(CheckResult(
                category="Python",
                name="venv module",
                status=CheckStatus.WARN,
                message="venv module not available ⚠",
                recommendation="Install python3-venv package",
                score=50
            ))

        return results

    def check_ai_agent_tools(self) -> List[CheckResult]:
        """Check for installed AI coding agent tools"""
        results = []

        ai_tools = {
            "Claude Code": "claude",
            "Codex CLI": "codex",
            "Gemini CLI": "gemini",
            "Aider": "aider",
            "Continue": "continue",
            "Open Interpreter": "interpreter",
            "Ollama": "ollama"
        }

        installed_tools = []
        for name, cmd in ai_tools.items():
            if shutil.which(cmd):
                installed_tools.append(name)
                results.append(CheckResult(
                    category="AI Tools",
                    name=name,
                    status=CheckStatus.PASS,
                    message=f"{name} is installed ✓",
                    score=100
                ))

        if not installed_tools:
            results.append(CheckResult(
                category="AI Tools",
                name="AI Coding Agents",
                status=CheckStatus.INFO,
                message="No AI coding agents detected",
                details="Consider installing Claude Code, Codex CLI, or Aider",
                recommendation="Visit: https://docs.anthropic.com/claude-code",
                score=0
            ))

        return results

    def check_git_configuration(self) -> List[CheckResult]:
        """Check Git configuration"""
        results = []

        # Check if git is installed
        git_cmd = shutil.which("git")
        if not git_cmd:
            results.append(CheckResult(
                category="Git",
                name="Git Installation",
                status=CheckStatus.FAIL,
                message="Git not found ✗",
                recommendation="Install Git: https://git-scm.com/downloads",
                score=0
            ))
            return results

        results.append(CheckResult(
            category="Git",
            name="Git Installation",
            status=CheckStatus.PASS,
            message="Git is installed ✓",
            score=100
        ))

        # Check git config
        configs_to_check = [
            ("user.name", "Git Username", "git config --global user.name 'Your Name'"),
            ("user.email", "Git Email", "git config --global user.email 'your@email.com'")
        ]

        for config_key, config_name, fix_cmd in configs_to_check:
            code, out, err = self.run_command(["git", "config", config_key])
            if code == 0 and out.strip():
                results.append(CheckResult(
                    category="Git",
                    name=config_name,
                    status=CheckStatus.PASS,
                    message=f"{config_name} is set ✓",
                    score=100
                ))
            else:
                results.append(CheckResult(
                    category="Git",
                    name=config_name,
                    status=CheckStatus.WARN,
                    message=f"{config_name} not set ⚠",
                    recommendation=f"Set with: {fix_cmd}",
                    score=50
                ))

        # Check for .gitignore global
        gitignore_global = Path.home() / ".gitignore_global"
        if gitignore_global.exists():
            results.append(CheckResult(
                category="Git",
                name="Global .gitignore",
                status=CheckStatus.PASS,
                message="Global .gitignore exists ✓",
                score=100
            ))
        else:
            results.append(CheckResult(
                category="Git",
                name="Global .gitignore",
                status=CheckStatus.INFO,
                message="No global .gitignore",
                recommendation="Create one: git config --global core.excludesfile ~/.gitignore_global",
                score=70
            ))

        return results

    def check_system_resources(self) -> List[CheckResult]:
        """Check system resources"""
        results = []

        # Check memory
        try:
            if platform.system() == "Linux":
                with open("/proc/meminfo", "r") as f:
                    mem_info = f.read()
                    total_match = re.search(r"MemTotal:\s+(\d+)", mem_info)
                    if total_match:
                        total_mb = int(total_match.group(1)) / 1024
                        total_gb = total_mb / 1024
                        if total_gb >= 8:
                            results.append(CheckResult(
                                category="Resources",
                                name="Memory",
                                status=CheckStatus.PASS,
                                message=f"{total_gb:.1f} GB RAM ✓",
                                details="Sufficient memory for AI coding agents",
                                score=100
                            ))
                        elif total_gb >= 4:
                            results.append(CheckResult(
                                category="Resources",
                                name="Memory",
                                status=CheckStatus.WARN,
                                message=f"{total_gb:.1f} GB RAM ⚠",
                                details="Minimum recommended for AI agents",
                                recommendation="Consider upgrading to 8GB+ for better performance",
                                score=60
                            ))
                        else:
                            results.append(CheckResult(
                                category="Resources",
                                name="Memory",
                                status=CheckStatus.FAIL,
                                message=f"{total_gb:.1f} GB RAM ✗",
                                details="Insufficient memory for AI coding agents",
                                recommendation="Upgrade to at least 8GB RAM",
                                score=30
                            ))
            elif platform.system() == "Darwin":  # macOS
                code, out, err = self.run_command(["sysctl", "-n", "hw.memsize"])
                if code == 0:
                    total_bytes = int(out.strip())
                    total_gb = total_bytes / (1024**3)
                    if total_gb >= 8:
                        results.append(CheckResult(
                            category="Resources",
                            name="Memory",
                            status=CheckStatus.PASS,
                            message=f"{total_gb:.1f} GB RAM ✓",
                            score=100
                        ))
                    else:
                        results.append(CheckResult(
                            category="Resources",
                            name="Memory",
                            status=CheckStatus.WARN,
                            message=f"{total_gb:.1f} GB RAM ⚠",
                            recommendation="Consider upgrading to 8GB+ for better performance",
                            score=60
                        ))
        except Exception as e:
            results.append(CheckResult(
                category="Resources",
                name="Memory",
                status=CheckStatus.INFO,
                message="Could not detect memory",
                details=str(e),
                score=50
            ))

        # Check disk space
        try:
            stat = shutil.disk_usage("/")
            free_gb = stat.free / (1024**3)
            if free_gb >= 50:
                results.append(CheckResult(
                    category="Resources",
                    name="Disk Space",
                    status=CheckStatus.PASS,
                    message=f"{free_gb:.1f} GB free ✓",
                    score=100
                ))
            elif free_gb >= 20:
                results.append(CheckResult(
                    category="Resources",
                    name="Disk Space",
                    status=CheckStatus.WARN,
                    message=f"{free_gb:.1f} GB free ⚠",
                    recommendation="Consider freeing up disk space",
                    score=70
                ))
            else:
                results.append(CheckResult(
                    category="Resources",
                    name="Disk Space",
                    status=CheckStatus.FAIL,
                    message=f"{free_gb:.1f} GB free ✗",
                    recommendation="Free up disk space immediately",
                    score=30
                ))
        except Exception as e:
            results.append(CheckResult(
                category="Resources",
                name="Disk Space",
                status=CheckStatus.INFO,
                message="Could not check disk space",
                score=50
            ))

        return results

    def check_development_tools(self) -> List[CheckResult]:
        """Check development tools"""
        results = []

        tools = {
            "Node.js": ("node", "--version"),
            "npm": ("npm", "--version"),
            "Docker": ("docker", "--version"),
            "VS Code": ("code", "--version"),
            "curl": ("curl", "--version"),
            "wget": ("wget", "--version"),
            "jq": ("jq", "--version"),
            "tree": ("tree", "--version")
        }

        for name, (cmd, arg) in tools.items():
            tool_path = shutil.which(cmd)
            if tool_path:
                code, out, err = self.run_command([cmd, arg])
                version = (out.strip().split('\n')[0] if out else "Unknown")[:30]
                results.append(CheckResult(
                    category="Dev Tools",
                    name=name,
                    status=CheckStatus.PASS,
                    message=f"Installed: {version} ✓",
                    score=100
                ))
            else:
                results.append(CheckResult(
                    category="Dev Tools",
                    name=name,
                    status=CheckStatus.INFO,
                    message=f"Not installed",
                    recommendation=f"Install {name} for enhanced functionality",
                    score=0
                ))

        return results

    def check_environment_variables(self) -> List[CheckResult]:
        """Check important environment variables"""
        results = []

        # Check for API keys (without exposing them)
        api_keys = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "DEEPSEEK_API_KEY"]
        found_keys = []
        for key in api_keys:
            if os.environ.get(key):
                found_keys.append(key.replace("_API_KEY", ""))

        if found_keys:
            results.append(CheckResult(
                category="Environment",
                name="API Keys",
                status=CheckStatus.PASS,
                message=f"Found: {', '.join(found_keys)} ✓",
                details="API keys are configured for AI services",
                score=100
            ))
        else:
            results.append(CheckResult(
                category="Environment",
                name="API Keys",
                status=CheckStatus.INFO,
                message="No AI API keys detected",
                recommendation="Set API keys in your shell profile for AI agent access",
                score=50
            ))

        # Check PATH
        path = os.environ.get("PATH", "")
        path_dirs = path.split(os.pathsep)
        results.append(CheckResult(
            category="Environment",
            name="PATH",
            status=CheckStatus.PASS,
            message=f"{len(path_dirs)} directories in PATH ✓",
            score=100
        ))

        # Check for common config files
        config_files = {
            ".bashrc": "Bash config",
            ".zshrc": "Zsh config",
            ".bash_profile": "Bash profile",
            ".zsh_profile": "Zsh profile"
        }

        home = Path.home()
        found_configs = []
        for filename, desc in config_files.items():
            if (home / filename).exists():
                found_configs.append(desc)

        if found_configs:
            results.append(CheckResult(
                category="Environment",
                name="Shell Config",
                status=CheckStatus.PASS,
                message=f"Found: {', '.join(found_configs[:2])} ✓",
                score=100
            ))

        return results

    def run_all_checks(self):
        """Run all environment checks"""
        self.results = []

        print(f"{Colors.BOLD}🔧 Running Environment Checks...{Colors.RESET}\n")

        checks = [
            ("Python Environment", self.check_python_environment),
            ("AI Agent Tools", self.check_ai_agent_tools),
            ("Git Configuration", self.check_git_configuration),
            ("System Resources", self.check_system_resources),
            ("Development Tools", self.check_development_tools),
            ("Environment Variables", self.check_environment_variables)
        ]

        for category_name, check_func in checks:
            print(f"{Colors.CYAN}Checking {category_name}...{Colors.RESET}")
            results = check_func()
            self.results.extend(results)
            print(f"  {Colors.GREEN}✓{Colors.RESET} {len(results)} checks completed\n")

    def print_results(self):
        """Print check results in a formatted way"""
        print(f"\n{Colors.BOLD}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}📊 DIAGNOSTIC RESULTS{Colors.RESET}")
        print(f"{Colors.BOLD}{'='*70}{Colors.RESET}\n")

        current_category = None
        for result in self.results:
            if result.category != current_category:
                current_category = result.category
                print(f"\n{Colors.BOLD}{Colors.CYAN}▶ {current_category}{Colors.RESET}")
                print("-" * 50)

            status_color = {
                CheckStatus.PASS: Colors.GREEN,
                CheckStatus.WARN: Colors.YELLOW,
                CheckStatus.FAIL: Colors.RED,
                CheckStatus.INFO: Colors.BLUE
            }.get(result.status, Colors.WHITE)

            status_icon = {
                CheckStatus.PASS: "✓",
                CheckStatus.WARN: "⚠",
                CheckStatus.FAIL: "✗",
                CheckStatus.INFO: "ℹ"
            }.get(result.status, "•")

            print(f"  {status_color}{status_icon}{Colors.RESET} {Colors.BOLD}{result.name}{Colors.RESET}")
            print(f"    Status: {status_color}{result.message}{Colors.RESET}")

            if result.details:
                print(f"    Details: {result.details}")
            if result.recommendation:
                print(f"    {Colors.YELLOW}💡 {result.recommendation}{Colors.RESET}")

    def calculate_score(self) -> int:
        """Calculate overall environment score"""
        if not self.results:
            return 0

        total = sum(r.score for r in self.results)
        max_possible = len(self.results) * 100
        self.total_score = total
        self.max_score = max_possible

        return int((total / max_possible) * 100) if max_possible > 0 else 0

    def print_summary(self):
        """Print summary and recommendations"""
        score = self.calculate_score()

        print(f"\n{Colors.BOLD}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}📈 ENVIRONMENT SCORE{Colors.RESET}")
        print(f"{Colors.BOLD}{'='*70}{Colors.RESET}\n")

        # Score bar
        bar_length = 40
        filled = int(bar_length * score / 100)
        bar = "█" * filled + "░" * (bar_length - filled)

        if score >= 80:
            score_color = Colors.GREEN
            rating = "Excellent"
        elif score >= 60:
            score_color = Colors.YELLOW
            rating = "Good"
        elif score >= 40:
            score_color = Colors.YELLOW
            rating = "Fair"
        else:
            score_color = Colors.RED
            rating = "Needs Improvement"

        print(f"  {score_color}{bar}{Colors.RESET}")
        print(f"  Score: {score_color}{score}/100{Colors.RESET} - {rating}")
        print()

        # Count by status
        pass_count = sum(1 for r in self.results if r.status == CheckStatus.PASS)
        warn_count = sum(1 for r in self.results if r.status == CheckStatus.WARN)
        fail_count = sum(1 for r in self.results if r.status == CheckStatus.FAIL)
        info_count = sum(1 for r in self.results if r.status == CheckStatus.INFO)

        print(f"  {Colors.GREEN}✓ Pass:{Colors.RESET} {pass_count}")
        print(f"  {Colors.YELLOW}⚠ Warning:{Colors.RESET} {warn_count}")
        print(f"  {Colors.RED}✗ Fail:{Colors.RESET} {fail_count}")
        print(f"  {Colors.BLUE}ℹ Info:{Colors.RESET} {info_count}")

        # Recommendations
        print(f"\n{Colors.BOLD}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}💡 RECOMMENDATIONS{Colors.RESET}")
        print(f"{Colors.BOLD}{'='*70}{Colors.RESET}\n")

        failed_checks = [r for r in self.results if r.status in (CheckStatus.FAIL, CheckStatus.WARN)]
        if failed_checks:
            print("Priority fixes:")
            for check in failed_checks[:5]:
                if check.recommendation:
                    print(f"  {Colors.YELLOW}• [{check.category}] {check.name}{Colors.RESET}")
                    print(f"    {check.recommendation}")
        else:
            print(f"  {Colors.GREEN}✓ Your environment looks great! No critical issues found.{Colors.RESET}")

        print()

    def export_json(self, filename: str):
        """Export results to JSON file"""
        data = {
            "version": __version__,
            "system_info": asdict(self.system_info) if self.system_info else {},
            "score": self.calculate_score(),
            "results": [
                {
                    "category": r.category,
                    "name": r.name,
                    "status": r.status.value,
                    "message": r.message,
                    "details": r.details,
                    "recommendation": r.recommendation,
                    "score": r.score
                }
                for r in self.results
            ]
        }

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"{Colors.GREEN}✓ Results exported to {filename}{Colors.RESET}")

    def generate_report(self) -> str:
        """Generate a text report"""
        lines = [
            "DevCheck Pro - Environment Diagnostic Report",
            "=" * 50,
            "",
            f"Generated: {subprocess.check_output(['date']).decode().strip()}",
            f"Version: {__version__}",
            "",
            "System Information:",
            f"  OS: {self.system_info.os_name} {self.system_info.os_version}",
            f"  Architecture: {self.system_info.architecture}",
            f"  Python: {self.system_info.python_version}",
            "",
            f"Overall Score: {self.calculate_score()}/100",
            "",
            "Detailed Results:",
            "-" * 50,
        ]

        for result in self.results:
            lines.append(f"\n[{result.category}] {result.name}")
            lines.append(f"  Status: {result.status.value.upper()}")
            lines.append(f"  Message: {result.message}")
            if result.details:
                lines.append(f"  Details: {result.details}")
            if result.recommendation:
                lines.append(f"  Recommendation: {result.recommendation}")

        return "\n".join(lines)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="DevCheck Pro - AI Coding Agent Environment Diagnostic Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                 Run all checks
  %(prog)s --json report.json   Export results to JSON
  %(prog)s --report report.txt  Save text report
  %(prog)s --version       Show version
        """
    )

    parser.add_argument("--json", metavar="FILE", help="Export results to JSON file")
    parser.add_argument("--report", metavar="FILE", help="Save text report to file")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    args = parser.parse_args()

    # Create and run DevCheck Pro
    checker = DevCheckPro()
    checker.print_banner()
    checker.gather_system_info()
    checker.print_system_info()
    checker.run_all_checks()
    checker.print_results()
    checker.print_summary()

    # Export if requested
    if args.json:
        checker.export_json(args.json)

    if args.report:
        report = checker.generate_report()
        with open(args.report, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"{Colors.GREEN}✓ Report saved to {args.report}{Colors.RESET}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
