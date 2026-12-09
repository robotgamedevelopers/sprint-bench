"""Before editing the supplied starter, run python3 tests/check_starter_input.py from the card root.

This independent public smoke test instruments the original starter as an echo program.
An optional first argument selects another unedited public card directory.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, tempfile

def check(base, cache=None):
    spec=json.loads((base/'tests/check.json').read_bytes())
    lang=spec['language']
    name={'zig':'main.zig','lobster':'main.lobster','gdscript':'main.gd'}[lang]
    marker='# TODO: solve the problem' if lang=='gdscript' else '// TODO: solve'
    text=(base/name).read_text()
    lines=text.splitlines()
    assert 'canary' in lines[0]
    text='\n'.join(lines[1:])+'\n'
    if lang=='lobster':
        program=text.split(marker)[0]+"""let count, used = string_to_int(read_input_line(), 10)
assert used
for(count):
    let line = read_input_line()
    set_print_length(line.length + 10)
    print(line)
"""
    else:
        source=text.splitlines()
        i=next(i for i,l in enumerate(source) if marker in l)
        indent=source[i][:len(source[i])-len(source[i].lstrip())]
        code='print(input.sha256_text())' if lang=='gdscript' else 'try std.Io.File.stdout().writeStreamingAll(io, input.items);'
        source[i]=indent+code
        program='\n'.join(source)+'\n'
    with tempfile.TemporaryDirectory() as td:
        work=Path(td)
        (work/name).write_text(program)
        if lang=='godot' or lang=='gdscript':
            shutil.copy2(base/'project.godot',work/'project.godot')
            cmd=['godot','--headless','--no-header','--audio-driver','Dummy','--path','.','--script','res://main.gd']
        elif lang=='zig':
            binary=(cache or work)/('io-'+hashlib.sha256(program.encode()).hexdigest())
            if not binary.is_file():
                subprocess.run(['zig','build-exe','main.zig','-O','ReleaseSafe','-femit-bin='+str(binary)],cwd=work,check=True,timeout=180,capture_output=True)
            cmd=[str(binary)]
        else:cmd=['lobster',name]
        inputs=[c['stdin'].encode() for c in spec['cases']]
        if lang=='lobster':
            lines=[b'1' * 998,b'2' * 999,b'',b'3' * 1000,b'4' * 1998,b'x']
            inputs += [sep.join(lines)+end for sep in (b'\n',b'\r\n') for end in (b'',sep)]
            inputs += [b'',b'5'*999,b'6'*1000000]
        else:
            inputs += [b'',b'1\n3 7\n',b'1\n\n3 7\n',b'1\r\n3 7\r\n',b'word',b'x'*65536,b'a'*1048577+b'\nnext']
        for data in inputs:
            if lang=='lobster':
                rows=data.splitlines()
                want=b''.join(r+b'\n' for r in rows)
                wire=str(len(rows)).encode()+b'\n'+data
            else:
                wire=data
                want=hashlib.sha256(data).hexdigest().encode()+b'\n' if lang=='gdscript' else data
            proc=subprocess.run(cmd,input=wire,cwd=work,capture_output=True,timeout=45)
            assert proc.returncode==0 and proc.stdout==want,(name,len(data),proc.returncode,len(proc.stdout),proc.stderr[:200])
    return len(inputs)

if __name__=='__main__':
    print('public starter input checks passed',check(Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()))
