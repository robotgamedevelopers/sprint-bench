# canary: sprint-corpus-565e9936-5102-4386-9908-4936fa686a85
extends SceneTree


func _init() -> void:
	var bytes := PackedByteArray()
	while true:
		var chunk := OS.read_buffer_from_stdin(1 << 16)
		if chunk.is_empty():
			break
		bytes.append_array(chunk)
	var input: String = bytes.get_string_from_utf8()
	# TODO: solve the problem and print the answer
	quit()
