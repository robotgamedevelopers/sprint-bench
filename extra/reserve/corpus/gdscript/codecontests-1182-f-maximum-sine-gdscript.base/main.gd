# canary: sprint-corpus-e8f2ceb1-960c-4e42-95ba-a6e5541d7d18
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
