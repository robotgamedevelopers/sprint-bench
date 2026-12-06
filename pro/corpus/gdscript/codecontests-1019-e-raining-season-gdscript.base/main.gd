# canary: sprint-corpus-8fcc90cf-e97e-47d0-98b5-50150a6896fb
extends SceneTree


func _init() -> void:
	var input_lines: PackedStringArray = PackedStringArray()
	while true:
		var line: String = OS.read_string_from_stdin(1 << 20)
		if line.is_empty():
			break
		input_lines.append(line)
	var input: String = "".join(input_lines)
	# TODO: solve the problem and print the answer
	quit()
