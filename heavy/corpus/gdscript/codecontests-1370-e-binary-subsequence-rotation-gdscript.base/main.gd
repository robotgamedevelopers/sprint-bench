# canary: sprint-corpus-3b4c664e-6bb9-4980-9c6b-c11f1f12a407
extends SceneTree


func _init() -> void:
	var input: String = ""
	while true:
		var line: String = OS.read_string_from_stdin(1 << 20)
		if line.is_empty():
			break
		input += line
	# TODO: solve the problem and print the answer
	quit()
