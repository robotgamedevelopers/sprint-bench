# canary: sprint-corpus-0415d19b-c1c5-4fc1-9a5c-d5bc78817c16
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
