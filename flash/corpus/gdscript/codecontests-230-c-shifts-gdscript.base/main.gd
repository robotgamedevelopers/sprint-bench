# canary: sprint-corpus-eba76cf5-5a0e-4ee8-97a5-7be1299fe3e1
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
