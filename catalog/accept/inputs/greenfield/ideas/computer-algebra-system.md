# computer-algebra-system — Computer algebra system

## Persona

Mathematics teacher who wants each feature tried on the kind of exercises set in class and asks for the answers that were printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder run with unittest; main.py is the start of one command, chalk, whose smoke check adds 1/2 and 1/3 exactly and prints "5/6" followed by "chalk smoke ok". Use only the Python standard library: nothing installed from outside and no network. Generated exercise lists, timing tables and worksheet output go under scratch/, which is not kept in the repository; small expected-answer files the tests rely on live under tests/data/.

## Product thinking

I am a mathematics teacher and I want a tool that does algebra and calculus exactly, the way I would on the board, and shows its working so I can set and mark exercises. The hard parts are that 'simplify' has no single right answer, that two expressions which look different can be the same, that answers must stay exact with fractions and roots rather than decimals, and that the shown steps must be ones a pupil would recognise. The product needs a parser and printer for expressions, simplification, polynomial arithmetic, differentiation, rule-based integration, equation solving, exact numbers, matrices, step-by-step explanations and worksheet files that check pupils' answers.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Expression parser and printer** (add) | I'm starting chalk, a computer algebra system in Python that does algebra and calculus exactly and shows its working step by step. First, I want to type expressions the way I write them, such as 3x^2 - 2x(x+1) + sin(2x)/4, and have them read correctly and printed back neatly. Give me a prompt and a one-shot command mode, and try it on a few dozen sample expressions. | The one-shot command prints the expected form for all 40, and piping the same lines into the prompt gives the same 40 outputs. | A generated file of 40 sample expressions using powers, brackets, fractions and function calls, each paired with its expected printed form. | See S1 | None new |
| 2 | **Simplification and exact numbers** (add) | Now tidy expressions: collect like terms, cancel, combine powers, and put things in a standard order so that equal expressions print the same. Answers must also stay exact: keep fractions as fractions, roots as roots, and pi and e as symbols, simplified the way a mark scheme expects. | Simplify prints the expected form for all 60, such as 2x + 3x giving 5x and x^2 * x^3 giving x^5. Each number expression prints the expected exact form with no decimal point, such as 1/3 + 1/6 giving 1/2. | A generated list of 60 untidy expressions with repeated terms, cancellable factors and stacked powers, each with its expected tidy form. Plus a generated list of 60 number expressions mixing fractions, square roots, pi and e, each with its expected exact form. | See S2 | None new |
| 3 | **Polynomial arithmetic** (add) | Polynomials deserve proper treatment. Add, multiply and divide them with remainder, find the highest common factor of two, and factor them where possible. | Sums, products and highest common factors match those built from the known factors for all 50 pairs. | A generated set of 50 polynomial pairs with whole-number coefficients and degrees up to 8, built from known factors. | See S3 | None new |
| 4 | **Speed pass on exact arithmetic and polynomials** (optimise) | Measure before changing anything. Multiply two degree-500 polynomials, factor a degree-40 one and simplify a generated expression of 20,000 terms, and tell me where the time goes in each. Then speed up the slowest of the three and give me before and after times, with the results exactly the same. | The reply names where the time went in each of the three jobs and prints before and after times with the slowest one lower; the product agrees with a value check at 20 random whole numbers, the factors multiply back to the input, and the simplified text is identical before and after. | Generated from fixed seeds under scratch/: two degree-500 polynomials with whole-number coefficients of up to six digits, a degree-40 polynomial built from 8 known factors, and one expression of 20,000 terms with many like terms. | See S4 | None new |
| 5 | **Differentiation and integration by rules** (add) | Differentiate any expression with respect to a chosen letter, using the product, quotient and chain rules, and simplify the result to what a textbook would print. Then go the other way: integrate the kinds of expression met in a school course (powers, simple trigonometric and exponential forms, substitutions, by parts and fractions of polynomials) and say plainly when no answer can be found. | The printed derivative equals the stored one for all 50 after both are put in standard form. Each of the 80 integrands prints an answer whose derivative equals the integrand, and the 5 others print a plain "no answer found" line. | A generated list of 50 expressions built from products, quotients and nested functions, with textbook derivatives stored beside them. Plus a generated list of 80 integrands across six school-course kinds, and 5 with no elementary answer. | See S5 | None new |
| 6 | **Equation solving, matrices and linear systems** (add) | Solve equations for a chosen letter: linear, quadratic, those that factor, and simple ones with roots, exponentials or trigonometric functions. Give exact answers and all of them. Add matrices with exact entries too: arithmetic, determinant, inverse, and solving sets of linear equations, including those with no answer or many. | The printed answer set equals the stored set for all 60, including both roots of each quadratic. Each inverse times its matrix prints the identity exactly, determinants match stored values, and the systems are sorted into the right three kinds. | A generated list of 60 equations of five kinds, each with its full set of exact answers stored. Plus a generated set of 30 matrices from 2-by-2 to 6-by-6 with fraction entries and 15 linear systems: 5 with one answer, 5 with none and 5 with many. | See S6 | None new |
| 7 | **Fault hunt across the algebra** (reliability) | Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with value checks on thousands of random expressions: simplifying, expanding and factoring out must never change the value, every derivative must agree with a small-difference estimate, every integral must differentiate back, and every equation answer must satisfy its equation. Tell me what you found. | The run prints zero value mismatches for simplify, expand and factor-out over the 5,000 expressions, zero derivative mismatches, no integral that fails to differentiate back and no kept equation answer that fails put-back, with every fault found on the way listed by seed, cause and new test. | A generated set under scratch/ of 5,000 seeded random expressions up to six levels deep across every function kind, each with five sets of values chosen to avoid division by zero, plus 500 seeded equations. | See S7 | None new |
| 8 | **Tidy-up: rules as a named table** (refactor) | Simplifying, differentiating, integrating and solving are each a long chain of special cases written straight into the code, and nothing records which rule was used. Before step-by-step working, where every line must carry the name of its rule, turn each of the four into a table of small named rules applied by one shared engine. Nothing may behave differently: every test passes and saved exercises give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, all 600 saved exercises give byte-identical output before and after the tidy-up, and the notes list every rule by name under its family and describe the engine that applies them. | The sample lists from every earlier session gathered under scratch/ as about 600 saved exercises (expressions, untidy forms, exact numbers, polynomials, derivatives, integrands, equations, matrices), each with its output recorded before the tidy-up. | See S8 | None new |
| 9 | **Step-by-step explanations** (add) | I want the working, not just the answer. For simplifying, differentiating, integrating and solving, print each step with the name of the rule used, the way I would write it on the board. | Each problem prints numbered steps with a rule name on every line, and the last step equals the answer from the plain command. | A generated set of 20 problems, five each of simplifying, differentiating, integrating and solving, with expected step counts. | See S9 | None new |
| 10 | **Worksheet files and checks** (add) | Let me write a worksheet as a text file of questions with the commands to answer them, run it to produce an answer sheet with working, and mark a file of pupil answers against it. | Running the worksheet writes an answer sheet with 20 answers and working, and marking the pupil file prints 14 out of 20 with the 6 wrong question numbers. | A generated worksheet file of 20 questions with commands, plus a pupil answer file with 14 right and 6 wrong answers. | See S10 | None new |

## Session plans

### S1 — Expression parser and printer (add)

**Turn-1 intent:** I'm starting chalk, a computer algebra system in Python that does algebra and calculus exactly and shows its working step by step. First, I want to type expressions the way I write them, such as 3x^2 - 2x(x+1) + sin(2x)/4, and have them read correctly and printed back neatly. Give me a prompt and a one-shot command mode, and try it on a few dozen sample expressions.

**Fixtures:** A generated file of 40 sample expressions using powers, brackets, fractions and function calls, each paired with its expected printed form.

**Hidden checks:** The one-shot command prints the expected form for all 40, and piping the same lines into the prompt gives the same 40 outputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 40 expressions print as expected in both modes | Get the order of operations right for powers of powers, a minus sign before a power, and implied multiplication such as 2x and 3(x+1), and list the rule for each. | A table of 15 awkward inputs, such as 2^3^2, -x^2 and 3(x+1), prints the expected value or form for each, and the rules listing has one line per case. |
| With the awkward order-of-operations cases reading correctly | Report typing mistakes with a pointer to the position: unbalanced brackets, two operators in a row, an unknown function name, a stray symbol. | Four kinds of typing mistake each print an error with a pointer under the right character position. |
| When typing mistakes are pointed out at the right character | Print with only the brackets that are needed, and prove on 500 generated expressions that reading the printout gives back the same expression. | For 500 generated expressions, reading the printed form gives a tree equal to the original, and no printed form has a bracket pair that can be removed without changing the tree. |
| Now that printed forms read back to the same expression | Add a second printing style that lays fractions and powers out over several lines of plain text. | The multi-line output for 10 sample fractions and powers matches stored expected text line for line, with the fraction bar as wide as the longer part. |
| Given a multi-line layout that matches line for line | Let me give values to letters and get a number out, with clear messages for division by zero or the root of a negative. | Putting in values gives numbers equal to hand-computed ones to 10 digits, and division by zero and a root of a negative each print a named message. |
| Assuming values can be put in for letters | Let me name expressions and functions of my own, such as f(x) = x^2 + 1, and use them in later lines. | After defining f(x) = x^2 + 1 and a named expression, later lines using f(3) and the name print 10 and the stored expression. |

### S2 — Simplification and exact numbers (add)

**Turn-1 intent:** Now tidy expressions: collect like terms, cancel, combine powers, and put things in a standard order so that equal expressions print the same. Answers must also stay exact: keep fractions as fractions, roots as roots, and pi and e as symbols, simplified the way a mark scheme expects.

**Fixtures:** A generated list of 60 untidy expressions with repeated terms, cancellable factors and stacked powers, each with its expected tidy form. Plus a generated list of 60 number expressions mixing fractions, square roots, pi and e, each with its expected exact form.

**Hidden checks:** Simplify prints the expected form for all 60, such as 2x + 3x giving 5x and x^2 * x^3 giving x^5. Each number expression prints the expected exact form with no decimal point, such as 1/3 + 1/6 giving 1/2.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once both lists of 60 print their expected forms | Sort terms and factors into one fixed order so that a+b and b+a, or x*y*2 and 2*y*x, come out identical. | For 200 generated pairs that differ only in the order of terms and factors, both members print identical text. |
| With equal expressions printing identically whatever the order | Apply power and root rules only where they are valid, for example not turning the square root of x squared into x without saying x is not negative. | The square root of x squared prints as the absolute value of x, or stays as it is, and 20 other unsafe rewrites in a test list are left unapplied. |
| After unsafe rewrites are left unapplied | Add expand and factor-out-common-terms as separate commands, since they pull in opposite directions. | Expand turns (x+1)^3 into four terms, factor-out pulls 3x from 3x^2 + 6x, and neither command undoes the other's result unasked. |
| Now that expand and factor-out work as separate commands | Pull square factors out of roots, clear roots from the bottom of fractions, and combine like roots. | The square root of 72 prints as 6 root 2, 1 over root 2 prints as root 2 over 2, and root 8 plus root 2 prints as 3 root 2. |
| Provided roots simplify the way a mark scheme expects | Add complex numbers with exact parts: arithmetic, the two square roots, and quadratic answers when the part under the root is negative. | The quadratic x^2 + 2x + 5 gives -1 + 2i and -1 - 2i, and both square roots of 3 + 4i print as 2 + i and -2 - i. |
| Given exact complex answers for quadratics | Decide whether two exact expressions are equal, such as two nested-root forms of the same number, and say when it cannot be sure. | Two nested-root forms of the same number print "equal", an unequal pair prints "not equal", and a seeded hard pair prints "cannot be sure". |

### S3 — Polynomial arithmetic (add)

**Turn-1 intent:** Polynomials deserve proper treatment. Add, multiply and divide them with remainder, find the highest common factor of two, and factor them where possible.

**Fixtures:** A generated set of 50 polynomial pairs with whole-number coefficients and degrees up to 8, built from known factors.

**Hidden checks:** Sums, products and highest common factors match those built from the known factors for all 50 pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With sums, products and highest common factors matching the known factors | Do long division with quotient and remainder, in one letter with fraction coefficients, and check by multiplying back. | For 100 division cases with fraction coefficients, quotient times divisor plus remainder expands back to the dividend exactly. |
| When division multiplies back exactly | Find the highest common factor of two polynomials and use it to cancel fractions of polynomials to lowest terms. | Fractions of polynomials built with a known shared factor print in lowest terms with that factor gone from top and bottom. |
| After fractions of polynomials cancel to lowest terms | Factor polynomials with whole-number coefficients into pieces that cannot be split further, including repeated factors, and check by multiplying out. | For 100 polynomials built from known pieces, the printed factors multiply back to the input and include repeated factors with the right powers. |
| Assuming the printed factors multiply back to the input | Handle polynomials in several letters for add, multiply, expand and common factor. | Add, multiply, expand and common factor on 50 cases in x, y and z match values checked by putting in random whole numbers. |
| Now that several letters are handled | Split a fraction of polynomials into partial fractions, ready for integration later. | The partial fractions printed for 30 cases add back up to the original fraction when recombined. |
| Following partial fractions that add back up to the original | Find every whole-number and fraction root of a polynomial with whole-number coefficients, with how many times each one repeats, and say so plainly when there are none. | For 60 polynomials built from known roots the printed roots and repeat counts match the ones they were built from, and 10 polynomials built to have no such roots print "none". |

### S4 — Speed pass on exact arithmetic and polynomials (optimise)

**Turn-1 intent:** Measure before changing anything. Multiply two degree-500 polynomials, factor a degree-40 one and simplify a generated expression of 20,000 terms, and tell me where the time goes in each. Then speed up the slowest of the three and give me before and after times, with the results exactly the same.

**Fixtures:** Generated from fixed seeds under scratch/: two degree-500 polynomials with whole-number coefficients of up to six digits, a degree-40 polynomial built from 8 known factors, and one expression of 20,000 terms with many like terms.

**Hidden checks:** The reply names where the time went in each of the three jobs and prints before and after times with the slowest one lower; the product agrees with a value check at 20 random whole numbers, the factors multiply back to the input, and the simplified text is identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the slowest of the three is faster | Take the next slowest of the three jobs, show where its time goes, and speed that up too. | Before and after times for the second job are printed with the after figure lower, and its result is identical to the earlier one. |
| With two of the three jobs sped up | Time finding the highest common factor of two degree-200 polynomials with fraction coefficients and print the largest number met on the way. If the numbers swell, switch to a method that keeps them small. | The time and the digit count of the largest number met are printed before and after with both lower, and the common factor is the same. |
| Should memory be the limit on larger expansions | Measure peak memory while expanding (x + y + z)^30, say what holds it, and bring it down, for instance by storing equal sub-expressions once. | Peak memory for the expansion is printed before and after with the after figure lower, and the expanded text is identical. |
| Now that large expansions fit in less memory | Time reading and printing a generated file of 50,000 expression lines, find the slow part of the reader or the printer, and speed it up. | Lines per second for reading and for printing are printed before and after with both higher or equal and at least one higher, and the output file is byte-identical. |
| Given a faster reader and printer | Time the exact-number layer on its own: adding 5,000 fractions with large bottoms and pulling square factors out of the roots of 30-digit numbers. | Before and after times for both number jobs are printed with the after figures lower, and every result equals the earlier one exactly. |
| Before closing this round, provided the number layer got faster | Measure what a single one-shot command costs before it does any algebra, over 200 runs, and cut the start-up. | The average time of a one-shot run of a trivial expression is printed before and after with the after figure lower, and the 40 sample expressions print the same as before. |

### S5 — Differentiation and integration by rules (add)

**Turn-1 intent:** Differentiate any expression with respect to a chosen letter, using the product, quotient and chain rules, and simplify the result to what a textbook would print. Then go the other way: integrate the kinds of expression met in a school course (powers, simple trigonometric and exponential forms, substitutions, by parts and fractions of polynomials) and say plainly when no answer can be found.

**Fixtures:** A generated list of 50 expressions built from products, quotients and nested functions, with textbook derivatives stored beside them. Plus a generated list of 80 integrands across six school-course kinds, and 5 with no elementary answer.

**Hidden checks:** The printed derivative equals the stored one for all 50 after both are put in standard form. Each of the 80 integrands prints an answer whose derivative equals the integrand, and the 5 others print a plain "no answer found" line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the stored derivatives matched and the integrals differentiating back | Cover powers with letters in the exponent, logarithms, exponentials, all trigonometric functions and their inverses, and roots. | A table of 40 function kinds, among them x^x, logarithms, inverse trigonometric functions and roots, prints the expected derivative for each. |
| After all 40 function kinds differentiate as expected | Add second and higher derivatives and derivatives with respect to several letters in turn. | The third derivative of x^5 prints 60x^2, and mixed derivatives with respect to x then y equal those with respect to y then x on 20 cases. |
| Now that higher and mixed derivatives work | Find turning points of a function, classify each as peak, dip or neither, and give the tangent line at a chosen point. | For x^3 - 3x the tool lists a peak at x = -1 and a dip at x = 1, and the tangent at x = 2 prints as y = 9x - 16. |
| Given correct turning points and tangent lines | Check every answer by differentiating it and comparing with the original; never print an answer that fails. | With a test switch that forces a wrong rule, the answer is withheld and "no answer found" is printed instead. |
| Assuming no integral is printed unless it differentiates back | Do integration by parts, including the cases that need it twice and the ones that come back round to the start. | The integrals of x^2*e^x and e^x*sin(x) print answers that pass the derivative check, and a verbose line for the first shows integration by parts was applied twice. |
| Once the by-parts cases that come back round are solved | Do definite integrals with exact answers, and warn when the function blows up inside the range. | The integral of x^2 from 0 to 3 prints exactly 9, and 1/x from -1 to 1 prints a warning that the function blows up inside the range. |

### S6 — Equation solving, matrices and linear systems (add)

**Turn-1 intent:** Solve equations for a chosen letter: linear, quadratic, those that factor, and simple ones with roots, exponentials or trigonometric functions. Give exact answers and all of them. Add matrices with exact entries too: arithmetic, determinant, inverse, and solving sets of linear equations, including those with no answer or many.

**Fixtures:** A generated list of 60 equations of five kinds, each with its full set of exact answers stored. Plus a generated set of 30 matrices from 2-by-2 to 6-by-6 with fraction entries and 15 linear systems: 5 with one answer, 5 with none and 5 with many.

**Hidden checks:** The printed answer set equals the stored set for all 60, including both roots of each quadratic. Each inverse times its matrix prints the identity exactly, determinants match stored values, and the systems are sorted into the right three kinds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the stored answer sets and the matrix checks all match | Check every answer by putting it back in, and discard false answers created by squaring both sides, saying which were discarded. | For sqrt(x+3) = x - 3 the tool prints x = 6 and reports x = 1 as discarded, and every kept answer in the test list passes put-back. |
| With false answers discarded and named | Give the general answer for periodic equations, such as sin(x) = 1/2, with a whole-number parameter, and list those in a range I give. | The general answer to sin(x) = 1/2 prints two families with a whole-number parameter, and the list in the range 0 to 4 pi has 4 values. |
| Now that periodic equations give their general answer | Solve inequalities and print the answer as ranges, including ones with fractions where the sign flips. | Twenty inequalities print ranges that agree with a numeric sign test at 100 sample points each, including ones with the unknown in the bottom of a fraction. |
| When inequality ranges agree with the numeric sign test | Reduce a matrix to row-reduced form with exact fractions and list each row operation used. | Applying the listed row operations in order to the starting matrix gives the printed row-reduced form, on 20 cases. |
| Provided the listed row operations reproduce the row-reduced form | For a system with many answers, give the general answer with free parameters; for one with none, show the contradictory row. | For the many-answer systems the general answer satisfies every equation for 5 random parameter values, and each no-answer system shows a row reading 0 = non-zero. |
| Given all three kinds of system handled | Allow letters as entries and give the determinant and inverse as simplified expressions. | The determinant of a 2-by-2 matrix with entries a, b, c, d prints a*d - b*c, and a letter inverse times its matrix simplifies to the identity. |

### S7 — Fault hunt across the algebra (reliability)

**Turn-1 intent:** Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with value checks on thousands of random expressions: simplifying, expanding and factoring out must never change the value, every derivative must agree with a small-difference estimate, every integral must differentiate back, and every equation answer must satisfy its equation. Tell me what you found.

**Fixtures:** A generated set under scratch/ of 5,000 seeded random expressions up to six levels deep across every function kind, each with five sets of values chosen to avoid division by zero, plus 500 seeded equations.

**Hidden checks:** The run prints zero value mismatches for simplify, expand and factor-out over the 5,000 expressions, zero derivative mismatches, no integral that fails to differentiate back and no kept equation answer that fails put-back, with every fault found on the way listed by seed, cause and new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the value checks come back clean | Go through every way a typed line can be malformed: a bracket missing at each possible position, an empty line, operators with nothing between them, a number thousands of digits long, characters that are not on a keyboard, a single line of 100 KB. | A generated list of 300 malformed lines gives for each an error with a pointer to a sensible position and no stack trace, in both the prompt and the one-shot mode. |
| With malformed typing handled | Push depth and size: brackets nested 50,000 deep, a sum of 100,000 terms, 2 to the power 100,000, a request to expand something to the billionth power. Each must work or be refused with the limit named. | Each case prints a correct result or a refusal naming the limit, none fails from running out of call depth, and each has a named test. |
| Should any of those cases have needed a fix | Hunt for rewrites that are only true under conditions: cancelling something that can be zero, roots of squares, logarithms of products, zero to the power zero, solving steps that divide by the unknown and lose an answer. | A list of at least 60 such traps shows each one left alone, printed with its condition, or answered in full, and numeric sampling at negative, zero and positive values finds no case where the printed result is wrong. |
| Now that conditional rewrites are safe | Check the exact-number layer against a second way of working: the language's own fraction type and long decimals, over many thousands of random sums, products, powers and root simplifications. | 20,000 seeded number operations agree exactly with the built-in fraction type, and 2,000 root and nested-root results agree with a 40-digit decimal evaluation. |
| Given exact numbers that agree with the second method | Test solving and matrices by independent routes: equations built from known roots, linear systems solved a second way through determinants, inverses multiplied back, and the none, one or many verdict compared with the rank. | 1,000 equations built from known roots return exactly those roots, 500 random systems agree between the two methods, every inverse times its matrix is the identity, and each verdict matches the rank test. |
| Before moving on, provided both routes agree | Look for output that is not stable: print, read and print again after every kind of operation in both printing styles, and run the same inputs in separate processes with different hash seeds. | For 5,000 expressions the second print equals the first in both styles, and ten runs of the sample lists from every earlier session under different hash seeds give byte-identical output. |

### S8 — Tidy-up: rules as a named table (refactor)

**Turn-1 intent:** Simplifying, differentiating, integrating and solving are each a long chain of special cases written straight into the code, and nothing records which rule was used. Before step-by-step working, where every line must carry the name of its rule, turn each of the four into a table of small named rules applied by one shared engine. Nothing may behave differently: every test passes and saved exercises give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** The sample lists from every earlier session gathered under scratch/ as about 600 saved exercises (expressions, untidy forms, exact numbers, polynomials, derivatives, integrands, equations, matrices), each with its output recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, all 600 saved exercises give byte-identical output before and after the tidy-up, and the notes list every rule by name under its family and describe the engine that applies them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved exercises give identical output from the rule tables | Each rule inspects the expression tree by hand to see whether it applies. Add one small matcher for a shape with named holes and rewrite the rules to use it. | All 600 saved exercises are still byte-identical, and the reply gives the number of rules now written as a shape plus a result. |
| With rules written as shapes | Whole numbers, fractions, roots and complex numbers are told apart by kind tests scattered through the code. Put them behind one number interface. | The 60 exact-number samples, the root simplifications and the complex quadratic answers print exactly as recorded. |
| Should the standard order still be decided in two places | The printer and the simplifier each have their own idea of the order of terms and factors. Make one ordering that both use. | The 200 reordered pairs still print identical text, and the print, read and print-again check passes on 500 generated expressions. |
| Now that one ordering is shared | Factoring, common factors, partial fractions and integration each convert between expression trees and polynomials in their own way. Make one conversion at the boundary of the polynomial code. | All recorded polynomial, partial-fraction and integration outputs are byte-identical, and a search finds the conversion in one place. |
| Given a single conversion to and from polynomials | The prompt and the one-shot mode handle commands with separate copies of the same code. Give them one dispatcher. | Piping the 600 saved exercises through the prompt and running them one-shot give the same recorded output as before in both modes. |
| Before step-by-step working is started, provided all recorded output still matches | Tidy the tests: one seeded random-expression generator in place of the copies, and the long value checks marked so the quick tests can run alone. | The same test names pass before and after, the count is not lower, and the time of the quick set is printed alongside the full set. |

### S9 — Step-by-step explanations (add)

**Turn-1 intent:** I want the working, not just the answer. For simplifying, differentiating, integrating and solving, print each step with the name of the rule used, the way I would write it on the board.

**Fixtures:** A generated set of 20 problems, five each of simplifying, differentiating, integrating and solving, with expected step counts.

**Hidden checks:** Each problem prints numbered steps with a rule name on every line, and the last step equals the answer from the plain command.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once every problem prints numbered steps ending in the plain answer | Keep steps at pupil level: one rule per line, no giant intermediate expressions, and trivial tidying merged into the step it belongs to. | No step line names more than one rule, no step expression is longer than three times the input, and the step counts fall within the expected ranges. |
| With steps kept at pupil level | For solving, show the same operation applied to both sides, and mark steps that might add or lose answers. | Solving steps show the operation written against both sides, and the squaring step in a root equation carries a "may add answers" mark. |
| After solving steps show the same operation on both sides | For integration, state the chosen method and why, and the substitution or the parts chosen. | Each integration problem opens with a line naming the method and reason, and substitution or parts problems state the chosen u. |
| Now that each integration opens with its method and reason | Offer three levels of detail (brief, normal, full) for the same problem. | Brief, normal and full outputs of one problem have rising line counts and the same final line. |
| Assuming the three levels of detail end on the same line | Check a pupil's line-by-line working typed into a file: say which line first goes wrong and what the correct next line would be. | For 10 generated working files with one seeded wrong line each, the tool names that line number and prints a correct next line equal in value to the line before. |
| Where a pupil's working is checked line by line | Recognise common slips, such as a dropped minus sign or a forgotten chain rule, and name the slip. | For 12 working files seeded with a dropped minus sign or a forgotten chain rule, the printed slip name matches the seeded one. |

### S10 — Worksheet files and checks (add)

**Turn-1 intent:** Let me write a worksheet as a text file of questions with the commands to answer them, run it to produce an answer sheet with working, and mark a file of pupil answers against it.

**Fixtures:** A generated worksheet file of 20 questions with commands, plus a pupil answer file with 14 right and 6 wrong answers.

**Hidden checks:** Running the worksheet writes an answer sheet with 20 answers and working, and marking the pupil file prints 14 out of 20 with the 6 wrong question numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the answer sheet is written and the pupil file scores 14 out of 20 | Accept a pupil answer that is equal but written differently, and separately flag one that is right but not fully simplified. | An answer of (x+1)^2 against x^2 + 2x + 1 is marked right, and 2/4 against 1/2 is marked right with a "not simplified" flag. |
| With equal answers accepted however they are written | Generate question variants from a template with random whole numbers under conditions, such as 'roots are whole numbers', repeatable from a seed. | The same seed gives the same 50 variants, a different seed gives different ones, and every variant meets its stated condition such as whole-number roots. |
| Now that variants repeat from a seed and meet their conditions | Produce 30 different versions of a 20-question worksheet with matching answer sheets, and time it. | The batch writes 30 worksheets and 30 answer sheets with no two worksheets identical, and prints the time taken. |
| Given 30 different worksheet versions with matching answer sheets | Mark a folder of 30 pupil answer files and write a results table per pupil and per question. | Marking a folder of 30 generated pupil files writes a table of 30 rows and 20 question columns whose totals match the seeded scores. |
| Should the results table match the seeded scores | Give partial credit rules: right method with an arithmetic slip, missing constant of integration, one of two roots. | Seeded answers with an arithmetic slip, a missing constant and one of two roots each get the partial mark the rule file sets. |
| Provided partial credit follows the rule file | Report which questions most pupils got wrong and the most common wrong answer for each. | The report lists the questions with the lowest pass share first and, for each, the wrong answer seen most often, matching the seeded errors. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
