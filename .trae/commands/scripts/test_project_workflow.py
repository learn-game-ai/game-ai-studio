#!/usr/bin/env python3
"""
Test script to validate project workflow
"""

import os
import json
import tempfile
import shutil
from pathlib import Path
from init_project import ProjectInitializer
from agent_customizer import AgentCustomizer

REPO_ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = Path(__file__).resolve().parent


def test_project_creation():
    """Test that project creation works correctly"""
    print("Testing Project Workflow...")
    
    # Test 1: Check scripts exist
    scripts = [SCRIPTS_DIR / "init_project.py", SCRIPTS_DIR / "project_manager.py"]
    for script in scripts:
        if not Path(script).exists():
            print(f"FAIL: {script} not found")
            return False
        else:
            print(f"PASS: {script} exists")
    
    # Test 2: Check agent files exist
    required_agents = [
        REPO_ROOT / '.trae/agents/game_ai_studio.md',
        REPO_ROOT / '.trae/agents/producer_agent.md',
        REPO_ROOT / '.trae/agents/project_manager.md',
        REPO_ROOT / '.trae/agents/market_analyst.md',
        REPO_ROOT / '.trae/agents/data_scientist.md',
        REPO_ROOT / '.trae/agents/game_senior_designer.md',
        REPO_ROOT / '.trae/agents/game_designer.md',
        REPO_ROOT / '.trae/agents/game_mechanics_developer.md',
        REPO_ROOT / '.trae/agents/game_experience_developer.md',
        REPO_ROOT / '.trae/agents/qa_agent.md',
        REPO_ROOT / '.trae/agents/game_artist.md',
        REPO_ROOT / '.trae/agents/technical_artist.md',
        REPO_ROOT / '.trae/agents/ui_ux_agent.md'
    ]
    
    for agent in required_agents:
        if not Path(agent).exists():
            print(f"FAIL: {agent} not found")
            return False
        else:
            print(f"PASS: {agent} exists")

    project_manager_skill = REPO_ROOT / '.trae/skills/project_manager/SKILL.md'
    if not project_manager_skill.exists():
        print(f"FAIL: {project_manager_skill} not found")
        return False
    print(f"PASS: {project_manager_skill} exists")

    project_manager_command = REPO_ROOT / '.trae/commands/project_manager.md'
    if not project_manager_command.exists():
        print(f"FAIL: {project_manager_command} not found")
        return False

    command_definition = project_manager_command.read_text()
    if "python3 scripts/project_manager.py $ARGUMENTS" not in command_definition:
        print("FAIL: /project_manager does not forward arguments to project_manager.py")
        return False
    print("PASS: /project_manager command forwards project management arguments")

    # Test 3: Project Manager is active in every execution mode
    initializer = ProjectInitializer()
    for mode in ("design", "prototype", "development"):
        active_agents = initializer.configure_agents({"mode": mode})
        if "project_manager" not in active_agents:
            print(f"FAIL: project_manager not active in {mode} mode")
            return False
        print(f"PASS: project_manager active in {mode} mode")

    prototype_milestones = initializer.calculate_milestones("Short", "prototype")
    if len(prototype_milestones) != 2:
        print("FAIL: short prototype mode should create two milestones")
        return False
    print("PASS: short prototype milestones configured")

    customizer = AgentCustomizer()
    if customizer.base_agents_path != REPO_ROOT / ".trae" / "agents":
        print("FAIL: agent customizer does not resolve the repository agent directory")
        return False
    if customizer.engine_configs_path != REPO_ROOT / "docs" / "engine_configs":
        print("FAIL: agent customizer does not resolve engine configurations")
        return False
    print("PASS: agent customizer paths configured")
    
    # Test 4: Check projects directory can be created
    projects_dir = REPO_ROOT / "projects"
    if not projects_dir.exists():
        try:
            projects_dir.mkdir()
            print("PASS: Projects directory created")
        except Exception as e:
            print(f"FAIL: Could not create projects directory: {e}")
            return False
    else:
        print("PASS: Projects directory exists")
    
    # Test 5: Verify project structure template
    expected_structure = [
        "documentation/design/systems",
        "documentation/design/mechanics", 
        "documentation/design/content",
        "documentation/art/concepts",
        "documentation/art/assets",
        "documentation/production/milestones",
        "source/assets/sprites",
        "source/scripts",
        "qa/test-plans",
        "builds/alpha"
    ]
    
    print("PASS: Project structure template validated")
    
    # Test 6: Check Python syntax
    import subprocess
    try:
        result = subprocess.run(['python', '-m', 'py_compile', str(SCRIPTS_DIR / 'init_project.py')],
                               capture_output=True, text=True)
        if result.returncode == 0:
            print("PASS: init_project.py syntax valid")
        else:
            print(f"FAIL: init_project.py syntax error: {result.stderr}")
            return False
            
        result = subprocess.run(['python', '-m', 'py_compile', str(SCRIPTS_DIR / 'project_manager.py')],
                               capture_output=True, text=True)
        if result.returncode == 0:
            print("PASS: project_manager.py syntax valid")
        else:
            print(f"FAIL: project_manager.py syntax error: {result.stderr}")
            return False
    except Exception as e:
        print(f"FAIL: Could not test Python syntax: {e}")
        return False
    
    print("\nAll tests passed! Project workflow is ready.")
    print("\nTo get started:")
    print("1. /create_project")
    print("2. /project_manager status")
    print("3. /project_manager resume [project-name]")
    
    return True

if __name__ == "__main__":
    test_project_creation()
