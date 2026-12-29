FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.6.14 /uv /usr/local/bin/uv
# In Linux, /usr/local/bin is the standard shelf for manually installed, system-wide tools (binaries you drop in yourself rather than OS-packaged programs).
# What lives here: Executable programs (like uv, jq, or local scripts) that any user or command can run.
# bin directories hold executables (things you run directly in a shell)
# /usr/bin belongs to the OS package manager (apt); mixing custom binaries there can collide with system updates.



WORKDIR /app

ENV UV_PROJECT_ENVIRONMENT=/opt/venv

# If you do not set UV_PROJECT_ENVIRONMENT, uv defaults to a .venv directory inside your project root (<project-root>/.venv, which in your Dockerfile is /app/.venv).
# Why override it to /opt/venv:
#     - Isolation from app code: Keeps Python packages outside /app so COPY . . or future multi-stage copies do not mix code and environment state.


COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .

ENV PATH="/opt/venv/bin:$PATH"
# adding UV_PROJECT_ENVIRONMENT to the PATH allows uv to find the Python interpreter and installed packages in /opt/venv/bin when running commands like uv run or uv shell.

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
