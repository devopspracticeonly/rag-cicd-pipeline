<html>
<body>
<!--StartFragment--><html><head></head><body><p>Absolutely. For DevOps interviews, understand <strong>rebase and cherry-pick through a small Git lab</strong>, not just definitions.</p><h2>1. Git Rebase — What is it?</h2><p><strong>Rebase means moving your branch's commits on top of the latest commit of another branch.</strong></p><p>Suppose you have:</p><pre><code class="language-text">A---B---C        main
     \
      D---E      feature</code></pre><p><code inline="">main</code> moved forward with <code inline="">C</code>, while your feature branch has <code inline="">D</code> and <code inline="">E</code>.</p><p>If you run:</p><pre><code class="language-bash">git checkout feature
git rebase main</code></pre><p>Git rewrites the feature commits:</p><pre><code class="language-text">A---B---C---D'---E'    feature
         ^
        main</code></pre><p><code inline="">D</code> and <code inline="">E</code> become <code inline="">D'</code> and <code inline="">E'</code> because their commit hashes change.</p><h3>Why use rebase?</h3><ul><li><p>Keep a <strong>linear history</strong></p></li><li><p>Bring latest <code inline="">main</code> changes into your feature branch</p></li><li><p>Avoid unnecessary merge commits</p></li><li><p>Make PR history cleaner</p></li></ul><h3>Important</h3><p><strong>Rebase rewrites commit history.</strong></p><p>Therefore, avoid rebasing commits that other developers are already depending on, especially shared branches.</p><hr><h1>2. Rebase Hands-on Lab</h1><p>Let's create a completely safe local repository.</p><h3>Step 1 — Create repository</h3><pre><code class="language-bash">mkdir git-rebase-lab
cd git-rebase-lab

git init</code></pre><p>Configure identity if required:</p><pre><code class="language-bash">git config user.name "DevOps User"
git config user.email "devops@example.com"</code></pre><hr><h3>Step 2 — Create initial commit</h3><pre><code class="language-bash">echo "Application v1" &gt; app.txt

git add .
git commit -m "Initial application"</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline</code></pre><p>You should have:</p><pre><code class="language-text">xxxxxxx Initial application</code></pre><hr><h3>Step 3 — Create feature branch</h3><pre><code class="language-bash">git checkout -b feature</code></pre><p>Add feature code:</p><pre><code class="language-bash">echo "Feature A" &gt;&gt; app.txt

git add .
git commit -m "Add Feature A"</code></pre><p>Add another commit:</p><pre><code class="language-bash">echo "Feature B" &gt;&gt; app.txt

git add .
git commit -m "Add Feature B"</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline --graph --all</code></pre><p>You'll have:</p><pre><code class="language-text">* Feature B
* Feature A
* Initial application</code></pre><hr><h3>Step 4 — Make changes in main</h3><p>Switch to main:</p><pre><code class="language-bash">git checkout main</code></pre><p>Add a new change:</p><pre><code class="language-bash">echo "Production configuration" &gt;&gt; app.txt

git add .
git commit -m "Add production configuration"</code></pre><p>Now:</p><pre><code class="language-bash">git log --oneline --graph --all</code></pre><p>Conceptually:</p><pre><code class="language-text">          D  main
         /
A---B---C
     \
      E---F  feature</code></pre><hr><h3>Step 5 — Rebase feature onto main</h3><pre><code class="language-bash">git checkout feature
git rebase main</code></pre><p>Now check:</p><pre><code class="language-bash">git log --oneline --graph --all</code></pre><p>The history becomes approximately:</p><pre><code class="language-text">A---B---D---E'---F'
         ^
        main</code></pre><p>Your feature commits have been replayed <strong>after the latest main commit</strong>.</p><hr><h1>3. Rebase with Conflict</h1><p>This is very important for interviews.</p><p>Suppose both branches modify the same line.</p><p>Run:</p><pre><code class="language-bash">git checkout main</code></pre><p>Change the same line:</p><pre><code class="language-bash">echo "Main version" &gt; app.txt

git add .
git commit -m "Update application from main"</code></pre><p>Now:</p><pre><code class="language-bash">git checkout feature</code></pre><p>Modify the same line:</p><pre><code class="language-bash">echo "Feature version" &gt; app.txt

git add .
git commit -m "Update application from feature"</code></pre><p>Now:</p><pre><code class="language-bash">git rebase main</code></pre><p>You may get:</p><pre><code class="language-text">CONFLICT (content): Merge conflict in app.txt</code></pre><p>Check:</p><pre><code class="language-bash">git status</code></pre><p>Open the file:</p><pre><code class="language-bash">cat app.txt</code></pre><p>You'll see conflict markers:</p><pre><code class="language-text">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD
Main version
=======
Feature version
&gt;&gt;&gt;&gt;&gt;&gt;&gt; feature</code></pre><p>Edit the file and keep the desired version.</p><p>Then:</p><pre><code class="language-bash">git add app.txt
git rebase --continue</code></pre><p>If more conflicts occur, repeat:</p><pre><code class="language-bash"># Fix file
git add .
git rebase --continue</code></pre><h3>Abort rebase</h3><p>If you want to cancel:</p><pre><code class="language-bash">git rebase --abort</code></pre><p>This is a very important command to remember.</p><hr><h1>4. Cherry-pick — What is it?</h1><p><strong>Cherry-pick means taking a specific commit from one branch and applying that commit to another branch.</strong></p><p>Example:</p><pre><code class="language-text">main
A---B---C

feature
A---B---D---E</code></pre><p>Suppose you only want commit <code inline="">D</code> in <code inline="">main</code>.</p><p>You can do:</p><pre><code class="language-bash">git checkout main
git cherry-pick &lt;D-commit-hash&gt;</code></pre><p>Result:</p><pre><code class="language-text">A---B---C---D'</code></pre><p>Only <strong>that specific commit</strong> is brought over.</p><hr><h1>5. Cherry-pick Hands-on Lab</h1><p>We'll use the same repository.</p><p>Check branches:</p><pre><code class="language-bash">git branch</code></pre><p>Go to feature:</p><pre><code class="language-bash">git checkout feature</code></pre><p>Create a bug fix:</p><pre><code class="language-bash">echo "Critical bug fixed" &gt;&gt; app.txt

git add .
git commit -m "Fix critical production bug"</code></pre><p>Find the commit:</p><pre><code class="language-bash">git log --oneline</code></pre><p>Example:</p><pre><code class="language-text">abc1234 Fix critical production bug
def5678 Add Feature B
ghi9012 Add Feature A</code></pre><p>The commit we want is:</p><pre><code class="language-text">abc1234</code></pre><hr><h2>6. Cherry-pick that commit to main</h2><p>Switch to main:</p><pre><code class="language-bash">git checkout main</code></pre><p>Now:</p><pre><code class="language-bash">git cherry-pick abc1234</code></pre><p>Check:</p><pre><code class="language-bash">git log --oneline --graph --all</code></pre><p>The bug-fix commit is now present in <code inline="">main</code>.</p><h3>Important concept</h3><p>Cherry-pick creates a <strong>new commit</strong> on the target branch.</p><p>So even though the changes came from:</p><pre><code class="language-text">abc1234</code></pre><p>the resulting commit on <code inline="">main</code> will normally have a <strong>different hash</strong>.</p><hr><h1>7. Cherry-pick Conflict</h1><p>Just like rebase, cherry-pick can produce conflicts.</p><p>Run:</p><pre><code class="language-bash">git cherry-pick &lt;commit&gt;</code></pre><p>If conflict occurs:</p><pre><code class="language-bash">git status</code></pre><p>Fix the conflicting file.</p><p>Then:</p><pre><code class="language-bash">git add .
git cherry-pick --continue</code></pre><p>To cancel:</p><pre><code class="language-bash">git cherry-pick --abort</code></pre><hr><h1>8. Rebase vs Cherry-pick</h1>
Feature | Rebase | Cherry-pick
-- | -- | --
Purpose | Move/replay branch commits | Copy specific commit
Typical use | Sync feature with main | Bring one fix/change
Works with | Multiple commits/branch history | Individual selected commits
Changes commit hashes | Yes | New commit created
Rewrites history | Yes | No existing history rewritten
Common command | git rebase main | git cherry-pick <hash>
Conflict possible | Yes | Yes
Abort | git rebase --abort | git cherry-pick --abort

<hr><h1>9. Real DevOps Scenario</h1><h3>Scenario 1 — Rebase</h3><p>You're working on:</p><pre><code class="language-text">feature/login</code></pre><p>Meanwhile, developers have added many changes to:</p><pre><code class="language-text">main</code></pre><p>Before raising your PR, you want your branch updated with the latest <code inline="">main</code>.</p><pre><code class="language-bash">git checkout feature/login
git fetch origin
git rebase origin/main</code></pre><p>If conflicts:</p><pre><code class="language-bash"># Fix conflicts

git add .
git rebase --continue</code></pre><p>Then push:</p><pre><code class="language-bash">git push --force-with-lease origin feature/login</code></pre><p><strong>Why <code inline="">--force-with-lease</code>?</strong></p><p>Because rebase changes commit history, so a normal push may be rejected.</p><hr><h3>Scenario 2 — Cherry-pick</h3><p>Imagine:</p><pre><code class="language-text">main</code></pre><p>has a critical production bug.</p><p>A developer fixed it in:</p><pre><code class="language-text">feature/payment-fix</code></pre><p>You don't want all the feature branch changes. You only want the bug-fix commit.</p><p>Find commit:</p><pre><code class="language-bash">git log --oneline feature/payment-fix</code></pre><p>Then:</p><pre><code class="language-bash">git checkout main
git cherry-pick &lt;bug-fix-commit&gt;</code></pre><p>Now only that fix comes into <code inline="">main</code>.</p><hr><h1>10. Most Important Commands to Memorize</h1><h3>Rebase</h3><pre><code class="language-bash">git fetch origin
git checkout feature
git rebase origin/main</code></pre><p>Conflict:</p><pre><code class="language-bash">git status
# Fix conflict
git add .
git rebase --continue</code></pre><p>Cancel:</p><pre><code class="language-bash">git rebase --abort</code></pre><p>After rebase:</p><pre><code class="language-bash">git push --force-with-lease</code></pre><h3>Cherry-pick</h3><pre><code class="language-bash">git log --oneline
git checkout main
git cherry-pick &lt;commit-hash&gt;</code></pre><p>Conflict:</p><pre><code class="language-bash">git status
# Fix conflict
git add .
git cherry-pick --continue</code></pre><p>Cancel:</p><pre><code class="language-bash">git cherry-pick --abort</code></pre><hr><h2>🎯 Interview Answers</h2><p><strong>Q: What is Git rebase?</strong></p><blockquote><p>Rebase moves or replays my branch commits on top of the latest base branch commit, creating a cleaner linear history.</p></blockquote><p><strong>Q: What is cherry-pick?</strong></p><blockquote><p>Cherry-pick applies a specific commit from one branch to another without merging the entire branch.</p></blockquote><p><strong>Q: Rebase vs merge?</strong></p><blockquote><p>Merge preserves the existing branch history and creates a merge commit, while rebase rewrites commits and creates a linear history.</p></blockquote><p><strong>Q: When would you use cherry-pick?</strong></p><blockquote><p>When I need a specific bug fix or commit from another branch without bringing all the other changes.</p></blockquote><p><strong>Q: What if rebase causes conflicts?</strong></p><blockquote><p>I resolve the conflicts, run <code inline="">git add</code>, then <code inline="">git rebase --continue</code>. If I want to cancel, I use <code inline="">git rebase --abort</code>.</p></blockquote><p><strong>Memory trick:</strong></p><pre><code class="language-text">REBASE     → Move my branch onto latest base
CHERRY-PICK → Pick one specific commit
MERGE      → Combine branches</code></pre></body></html><!--EndFragment-->
</body>
</html>