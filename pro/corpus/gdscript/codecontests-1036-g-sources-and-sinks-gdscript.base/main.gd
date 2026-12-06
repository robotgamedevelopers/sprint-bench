# canary: sprint-corpus-2ead9111-29d5-47d9-9dbd-7f0f4c0e4dd1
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
