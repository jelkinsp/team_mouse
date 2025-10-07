import os
import signal
import time

try:
    import psutil
except ImportError:
    raise SystemExit("Instala psutil primero: pip install psutil")

# ===== Config =====
dry_run = False  # pon True para solo listar, False para matar
whitelist_cmdline_substrings = [
    # añade textos para excluir, por ejemplo rutas o nombres de scripts
    # r"\mi\proyecto\servidor.py",
    # "jupyter-notebook",
]
# ==================

me = os.getpid()
candidates = []

for p in psutil.process_iter(["pid", "name", "cmdline", "username"]):
    try:
        name = (p.info["name"] or "").lower()
        if name.startswith("python") and p.pid != me:
            cmd = " ".join(p.info.get("cmdline") or [])
            if any(s.lower() in cmd.lower() for s in whitelist_cmdline_substrings):
                continue
            candidates.append((p, cmd))
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

if not candidates:
    print("No se detectaron procesos de Python (aparte de este).")
    raise SystemExit(0)

print("Procesos objetivo:")
for p, cmd in candidates:
    print(f"- PID {p.pid:>6} | {p.name()} | {cmd}")

if dry_run:
    print("\n[DRY RUN] No se mató ningún proceso. Cambia dry_run=False para ejecutar.")
    raise SystemExit(0)

# Intento de cierre amable, luego forzado
for p, _ in candidates:
    try:
        p.terminate()  # equivalente a SIGTERM
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

gone, alive = psutil.wait_procs([p for p, _ in candidates], timeout=3.0)

# Forzar los que quedaron vivos
for p in alive:
    try:
        p.kill()  # SIGKILL/forzado
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

print(f"Terminados: {len(gone)} | Forzados: {len(alive)}")
