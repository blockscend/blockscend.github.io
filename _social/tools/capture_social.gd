extends Node3D
## Grava gameplay novo para as redes sociais (sem texto; textos entram na edição).
## Uso: xvfb-run godot --rendering-driver opengl3 --resolution 720x1280 --fixed-fps 30 \
##   --write-movie out.avi res://tools/capture_social.tscn -- theme=cyber cam=chase seed=5 dur=4 from=2 skin=ninja
## cam: chase | side | orbit | crane | pov | fall | wide

const AV = preload("res://tools/avatar_render.gd")

var t := 0.0
var dur := 4.0
var theme := "pastel"
var cam_mode := "chase"
var seed := 1037
var from := 1
var skin := ""
var preset := 0
var night := false
var lvl: Level
var cam: Camera3D
var hero: CharacterModel
var segs: Array = []
var pts: Array = []
var smooth_pos := Vector3.ZERO
var smooth_at := Vector3.ZERO
var first := true
var lineup: Array = []

func _ready() -> void:
	Game.data["quality"] = 2
	Game.data["sfx"] = false
	Game.data["music"] = false
	for a in OS.get_cmdline_user_args():
		var kv = a.split("=")
		if kv.size() < 2: continue
		match kv[0]:
			"theme": theme = kv[1]
			"cam": cam_mode = kv[1]
			"seed": seed = int(kv[1])
			"dur": dur = float(kv[1])
			"from": from = int(kv[1])
			"skin": skin = kv[1]
			"preset": preset = int(kv[1])
			"night": night = kv[1] == "1"
	cam = Camera3D.new()
	cam.fov = 64
	add_child(cam)
	cam.current = true
	var w := Themes.ORDER.find(theme)
	lvl = Level.new()
	lvl.theme_id = theme
	add_child(lvl)
	lvl.setup(seed, max(0, w), 0.35, 30)
	if night:
		lvl.set_sunset()
	for n in lvl.find_children("*", "Area3D", true, false):
		if n is Props.Coin:
			n.add_to_group("cap_coins")
			n.set_deferred("monitoring", false)
	var av: Dictionary = AV.PRESETS[preset % AV.PRESETS.size()]
	if skin != "":
		av = Game.skin_by_id(skin, av)
	hero = CharacterModel.new()
	add_child(hero)
	hero.build(av)
	_make_path()
	for a in OS.get_cmdline_user_args():
		if a.begins_with("skins="):
			hero.visible = false
			for c in get_tree().get_nodes_in_group("cap_coins"):
				c.queue_free()
			var ids = a.substr(6).split(",")
			for i in ids.size():
				var m = CharacterModel.new()
				add_child(m)
				m.build(Game.skin_by_id(ids[i], AV.PRESETS[i % AV.PRESETS.size()]))
				m.position = pts[0] + Vector3((i - (ids.size() - 1) * 0.5) * 1.25, 0, 0)
				m.rotation.y = PI
				lineup.append(m)

func _top(i: int) -> Vector3:
	return lvl._top_center(lvl.gen.plats[i])

func _make_path() -> void:
	var idx: Array = lvl.gen.main_idx if lvl.gen.main_idx.size() > 3 else range(lvl.gen.plats.size())
	var list: Array = []
	for k in range(from, min(idx.size(), from + 14)):
		pts.append(_top(idx[k]))
	var t0 := 0.0
	for k in range(pts.size() - 1):
		var a: Vector3 = pts[k]
		var b: Vector3 = pts[k + 1]
		var flat := Vector3(b.x - a.x, 0, b.z - a.z)
		var d := flat.length()
		# corre um pouco em cima da plataforma e pula para a próxima
		var run_end: Vector3 = a + flat.normalized() * min(1.2, d * 0.2)
		segs.append({"a": a, "b": run_end, "t0": t0, "t1": t0 + 0.22, "h": 0.0})
		t0 += 0.22
		var jt: float = clamp(d / 9.0, 0.42, 0.85)
		var h: float = max(1.2, (b.y - a.y) * 0.6 + 1.4)
		if cam_mode == "fall" and k == 2:
			# pulo curto: erra a plataforma e cai
			var sd: Vector3 = flat.normalized().cross(Vector3.UP)
			var miss: Vector3 = run_end + flat.normalized() * 2.0 + sd * 7.0 + Vector3(0, -16, 0)
			segs.append({"a": run_end, "b": miss, "t0": t0, "t1": t0 + 1.6, "h": 2.2})
			t0 += 1.6
			break
		print("JUMP %.3f %.3f" % [t0, t0 + jt])
		segs.append({"a": run_end, "b": b, "t0": t0, "t1": t0 + jt, "h": h})
		t0 += jt

func _at(tt: float) -> Array:
	for s in segs:
		if tt <= s["t1"]:
			var k: float = (tt - s["t0"]) / (s["t1"] - s["t0"])
			var p: Vector3 = s["a"].lerp(s["b"], k) + Vector3.UP * s["h"] * 4.0 * k * (1.0 - k)
			return [p, s["h"] == 0.0, s["h"] * 4.0 * (1.0 - 2.0 * k)]
	var last: Dictionary = segs[segs.size() - 1]
	return [last["b"], true, 0.0]

func _process(delta: float) -> void:
	t += delta
	var r = _at(t)
	if cam_mode == "loop":
		var ph := fmod(3.0 * t / dur, 1.0)
		var hy := 4.0 * ph * (1.0 - ph)
		r = [pts[0] + Vector3.UP * 1.4 * hy, ph < 0.04 or ph > 0.96, 1.4 * 4.0 * (1.0 - 2.0 * ph)]
	var p: Vector3 = r[0]
	var prev := hero.position
	hero.position = p
	var v := p - prev
	v.y = 0
	if v.length() > 0.001:
		hero.rotation.y = atan2(v.x, v.z) + PI
	hero.animate(delta, clamp(v.length() / max(delta, 0.001) / 7.0, 0.0, 1.0), r[1], r[2] * 3.0)
	for c in get_tree().get_nodes_in_group("cap_coins"):
		if not c.taken and c.global_position.distance_to(p + Vector3(0, 0.9, 0)) < 1.4:
			c.taken = true
	if lineup.size() > 0:
		for m in lineup:
			m.animate(delta, 0.0, true, 0.0)
		var c2: Vector3 = pts[0]
		var wd: float = max(3.2, lineup.size() * 1.25 * 0.95)
		cam.fov = 40
		cam.position = c2 + Vector3(0, 1.6, wd * 1.55 + 1.5)
		cam.look_at(c2 + Vector3(0, 1.0, 0))
		if t >= dur:
			get_tree().quit()
		return
	var ahead: Vector3 = _at(t + 0.6)[0]
	var dir := ahead - p
	dir.y = 0
	if dir.length() < 0.01: dir = Vector3.FORWARD
	dir = dir.normalized()
	var side := dir.cross(Vector3.UP)
	var from_p: Vector3
	var at: Vector3
	var k := t / dur
	match cam_mode:
		"side":
			from_p = p + side * 6.5 + Vector3(0, 1.6, 0) - dir * 1.5
			at = p + dir * 1.5 + Vector3(0, 1.0, 0)
		"orbit":
			var ang := t * 0.7
			from_p = p + Vector3(cos(ang), 0, sin(ang)) * 7.0 + Vector3(0, 2.5, 0)
			at = p + Vector3(0, 1.0, 0)
		"crane":
			var e := k * k * (3.0 - 2.0 * k)
			from_p = p - dir * (4.0 + e * 16.0) + side * (1.0 + e * 6.0) + Vector3(0, 2.0 + e * 13.0, 0)
			at = p + Vector3(0, 1.0, 0) + dir * (2.0 + e * 6.0)
		"loop":
			var c1: Vector3 = pts[0]
			hero.rotation.y = 0.0
			var ang3 := TAU * t / dur
			from_p = c1 + Vector3(cos(ang3), 0, sin(ang3)) * 6.0 + Vector3(0, 2.4, 0)
			at = c1 + Vector3(0, 1.1, 0)
			smooth_pos = from_p; smooth_at = at
		"pov":
			from_p = p - dir * 3.0 + Vector3(0, 2.7, 0)
			at = p + dir * 7.0 + Vector3(0, 0.4, 0)
		"wide":
			from_p = p - dir * 11.0 + side * 5.0 + Vector3(0, 7.0, 0)
			at = p + dir * 3.0
		"fall":
			from_p = p - dir * 4.5 + Vector3(0, 2.6, 0)
			if p.y < pts[2].y - 1.0:
				from_p = pts[2] + Vector3(0, 3.0, 0) - dir * 2.0
			at = p + Vector3(0, 0.8, 0)
		_:
			from_p = p - dir * 4.6 + side * 1.2 + Vector3(0, 2.2, 0)
			at = p + dir * 3.0 + Vector3(0, 1.0, 0)
	if first:
		smooth_pos = from_p; smooth_at = at; first = false
	var f: float = 1.0 if cam_mode == "loop" else min(1.0, delta * 5.0)
	smooth_pos = smooth_pos.lerp(from_p, f)
	smooth_at = smooth_at.lerp(at, f)
	cam.position = smooth_pos
	cam.look_at(smooth_at)
	if t >= dur:
		get_tree().quit()
