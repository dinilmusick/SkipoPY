from skipopy import SkipoApp, SkipoAppContract


def test_skipopy_parity():
    app = SkipoApp(SkipoAppContract(id="app1", name="Kone"))
    app.providers.register("supabase", "db", {"region": "us-east-1"})
    assert app.providers.get("supabase")["kind"] == "db"
    app.floks.ui.mount_panel("main", "Dashboard")
    app.agent.register_tool("echo", lambda x: f"echo:{x}")
    assert app.agent.run_task("echo", "ok") == "echo:ok"
    assert app.agent.traces == ["call:echo"]
    assert app.status() == {"app": "Kone", "valid": True, "layers": 6, "panels": 1}
