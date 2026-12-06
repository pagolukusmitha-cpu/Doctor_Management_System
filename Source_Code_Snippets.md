1. Starting the web server (Python):
   def main():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as server:
        url = f"http://127.0.0.1:{PORT}/"
        print(f"Doctor Management System running at {url}")
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
        server.serve_forever()

2. User Login Authentication (JavaScript):
   login: function(e) {
    e.preventDefault();
    var u = DB.users.find(function(x) {
        return x.user == $('lu').trim().toLowerCase()
            && x.pw == $('lp');
    });

    if (!u) {
        msg = 'Invalid username or password.';
        return go();
    }

    me = u;
    tab = TABS[u.role][0];
    go();
   }

3. Doctor Registration:
   addDoc: function(e) {
    e.preventDefault();
    var un = $('f_user').trim().toLowerCase();

    if (DB.users.some(function(x) {
        return x.user == un;
    })) {
        return say('That username is already taken.');
    }

    DB.users.push({
        id: nid(),
        name: $('f_name').trim(),
        user: un,
        pw: $('f_pw'),
        role: 'doctor'
    });

    save();
    say('Doctor registered.');
  }

4. Doctor Attendance:
   checkin: function() {
    var d = myDoc();
    var r = DB.att.find(function(a) {
        return a.did == d.id && a.date == today();
    });

    if (r) return say('Already checked in today.');

    DB.att.push({
        id: nid(),
        did: d.id,
        date: today(),
        status: 'Present',
        in: nowT(),
        out: ''
    });

    save();
   }

5. Doctor Leave Application:
   apply: function(e) {
    e.preventDefault();
    var d = myDoc();
    var f = $('l_f');
    var t = $('l_t');

    if (f < today()) return say('Start date cannot be in the past.');
    if (t < f) return say('End date cannot be before start date.');

    DB.leaves.push({
        id: nid(),
        did: d.id,
        from: f,
        to: t,
        reason: $('l_r'),
        status: 'Pending'
    });

    save();
    say('Leave request submitted.');
  }
