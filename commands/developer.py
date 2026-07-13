import os
import subprocess


class Developer:

    def open_vscode(self):
        subprocess.Popen("code")

    def open_terminal(self):
        subprocess.Popen("cmd")

    def open_powershell(self):
        subprocess.Popen("powershell")

    def open_git_bash(self):
        git_bash = r"C:\Program Files\Git\git-bash.exe"

        if os.path.exists(git_bash):
            subprocess.Popen(git_bash)

    def run_django(self, project_path):
        subprocess.Popen(
            "python manage.py runserver",
            cwd=project_path,
            shell=True
        )

    def run_react(self, project_path):
        subprocess.Popen(
            "npm start",
            cwd=project_path,
            shell=True
        )

    def run_next(self, project_path):
        subprocess.Popen(
            "npm run dev",
            cwd=project_path,
            shell=True
        )

    def pip_install(self, package):
        subprocess.Popen(
            f"pip install {package}",
            shell=True
        )

    def git_status(self, project_path):
        subprocess.Popen(
            "git status",
            cwd=project_path,
            shell=True
        )

    def git_pull(self, project_path):
        subprocess.Popen(
            "git pull",
            cwd=project_path,
            shell=True
        )

    def git_push(self, project_path):
        subprocess.Popen(
            "git push",
            cwd=project_path,
            shell=True
        )


developer = Developer()