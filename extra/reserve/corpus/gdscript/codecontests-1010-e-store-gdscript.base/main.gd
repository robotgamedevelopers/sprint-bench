# canary: sprint-corpus-2ab73a08-0200-460b-9f7a-3a213abc990d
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
