#!/usr/bin/env python3
"""Regression tests for the independent Phi sentence parser."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import phi_editions
from phi_sentence_validator import Lexicon, PhiParser
from validate_sentences import (
    ASSERTED_DOC_ROOTS,
    PROJECT_ROOT,
    iter_lexicon_examples,
    iter_markdown_examples,
)


class SentenceParserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lexicon = Lexicon.load()

    def setUp(self):
        self.parser = PhiParser(self.lexicon)

    def assertValid(self, text, *, fragments=False):
        result = self.parser.parse(text, allow_fragments=fragments)
        rendered = "\n".join(
            diagnostic.render(result.tokens) for diagnostic in result.diagnostics
        )
        self.assertTrue(result.ok, f"{text}\n{rendered}")
        self.assertIsNotNone(result.tree)
        return result

    def assertInvalid(self, text, code):
        result = self.parser.parse(text, allow_fragments=False)
        codes = {diagnostic.code for diagnostic in result.diagnostics}
        rendered = "\n".join(
            diagnostic.render(result.tokens) for diagnostic in result.diagnostics
        )
        self.assertIn(code, codes, f"{text}\n{rendered}")
        return result

    def test_earlier_editions_keep_their_roles_and_possessors(self):
        earlier = Path(sorted(phi_editions.EARLIER)[0])
        line = "tu mia ku thia shelu hu si theo. she ku tu sho te na nulae."
        self.assertEqual("si mia na thia shelu te hu theo. she ku tu sho tu ku nulae.",
                         phi_editions.validation_text(earlier, line))
        self.assertEqual(line, phi_editions.validation_text(Path("new.md"), line))
        parser = PhiParser(self.lexicon, bare_possessors=True)
        self.assertTrue(parser.parse("mia na thia shelu theo.").ok)
        self.assertFalse(parser.parse("mia na thia lea shelu theo.").ok)

    def test_linked_phrases_and_optional_openers(self):
        for text in (
            "mia thia lothea.",
            "si mia na thia te lothea.",
            "mia thia lea rilano thekao.",
            "lopia phialu milau.",
            "mia lea melu lea shelu ha nai.",
            "mia na thia lea ha serao shelu theo.",
            "ne sulae lea whomu mioru nai.",
            "mia na whu thia to kealo te theo.",
            "phao lea whu mia to nila shelu ha nai.",
            "na melu lea phao to nila.",
            "no thia lea shelu theo.",
            "pi no na thia lea ha lesawhi lea norui solae.",
            "mia tha thia mia lea nophi shane tho ma lesawhi.",
            "lo miona riso lea lo remo sheluo.",
            "lopia napa whiru kolame.",
            "mia te hu theo.",
            "mia to tu theo.",
            "mia ku theo.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_genitive_needs_two_sides_inside_a_phrase(self):
        for text in (
            "lea melu shua.", "mia lea shua.", "mia lea to shua.",
            "mia na lea shelu theo.", "mia lea na shelu theo.",
            "mia lea lea shelu theo.", "mia mua lea whomu menui.",
            "mia lea lo to shua.", "mia te lea melu shua.",
            "mia tha lea melu shua tho sano.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS146")
        self.assertInvalid("mia na thia shelu theo.", "PHS147")
        self.assertInvalid("mia melu shua.", "PHS147")
        self.assertInvalid("mia thia rilano thekao.", "PHS147")
        self.assertValid("mia thia nophi ka theo.")
        self.assertInvalid("mia lohau whelao nai.", "PHS147")
        self.assertInvalid("mia phao na wherule nai.", "PHS147")
        self.assertValid("mia lohau nai.")
        self.assertValid("mia melu theomi.")
        self.assertValid("mia lea phao lea kimopa.", fragments=True)
        self.assertValid("mia lea lopia to ke nulae.")
        self.assertInvalid("mia lopia to ke nulae.", "PHS147")
        self.assertValid("mia lea lohau whelao nai.")

    def test_basic_predicate_frames(self):
        for text in (
            "lopia thalo.",
            "phao nuore pilewha.",
            "whomu thiku nai.",
            "thepalu thiku to nai.",
            "shia noalu ki kelu.",
            "shia serao reshi kelu.",
            "mia roe kiru wholea kati.",
            "mua whomu therilu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_slot_zero_and_discourse(self):
        for text in (
            "re thia lumani lothea.",
            "no lumani naphe.",
            "su sila towhe nai.",
            "pi re thia po naphe.",
            "pi no ponu tapu.",
            "re whekai thia ma sano.",
            "re mia phe sua to whepu pho sano.",
            "thia hina nila.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_slot_one_order_and_manner(self):
        for text in (
            "mia to hu ke po ma shelomu.",
            "lopia se ka nulae.",
            "shia to shena nela kiro haolu.",
            "nophi to se ko kawhera.",
            "mia to ko ma kelomi.",
            "pe sukaro ma nai.",
            "whonepa hiso to se ka kelu.",
            "pheralu ruela hiso ka kelu.",
            "melu mia siora to ka kelu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_slot_two_nesting(self):
        for text in (
            "li ha lo melu shua.",
            "ha mo ko mioru peloru mua thepalu nai.",
            "lo ha ru thape.",
            "mia ru nuhe phaelo.",
            "ha likori lo nolika phirae nai.",
            "ne sa sulae shua.",
            "ne samira shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_numbers_quantifiers_and_classifiers(self):
        for text in (
            "ri himo pirumo shua.",
            "ta shao lipha shiro thuroa.",
            "ri rei ri lau ri phoi ri shao ri silero kerui nai.",
            "shao philo teku nai.",
            "theli phemi ta themo norola howhela.",
            "nu ta shao philo mua shemu nai.",
            "ria himo miona so shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_complement_frames(self):
        for text in (
            "siora tha ne sulae so shua tho shane.",
            "lopia phe pheralu so lepa pho ma sano.",
            "mia sha muila theula howhela sho ro haolu.",
            "mia sha kia. thia nosa hina phaelo sho to thilou.",
            "mia tha shia phe pheralu lepa pho sano tho remo.",
            "mia tha mia sha re ha nai sho haolu tho to thueli.",
            "mia phe sua to whepu pho sano.",
            "tupiwha phe keli mue kua whano pho to laeno nila.",
            "phe lo mia thela kau ha whireo kamo pho me shia reo nai.",
            "mia tha shia phe sua to whepu pho sano tho remo.",
            "mia phe shia phe sua to whepu pho sano pho phaelo.",
            "mia sha re shia to whepu sho to haolu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_possibility_frame(self):
        for text in (
            "tha shia so ma shua tho po nai.",
            "tha pheralu ma lepa tho po nai.",
            "tha ha peshiro whelathi ma nai tho po nai.",
            "tha shia so ma shua tho ke po nai.",
            "re tha shia so ma shua tho po nai.",
            "mia tha tha shia so ma shua tho po nai tho remo.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("shia so ma po shua.", "PHS100")
        self.assertInvalid("pheralu ma po lepa.", "PHS100")

    def test_relative_clauses(self):
        for text in (
            "whu sulopa ro pilewha miona shua.",
            "mia whu thia to pilewha sulopa nuola.",
            "whu mia mua to thalo shelira mioru nai.",
            "whu ha nai ha nai.",
            "shia mua nupira whu shia mua shareo to ki sahu sheloi tisole themone ki themio.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_adverbial_frames(self):
        for text in (
            "lao pheralu lepa lo mia mua whomu therilu.",
            "pheo melu shua mia sulopa pilewha.",
            "phoe melu shua mia sulopa pilewha.",
            "shai pheralu lepa lo mia thalo.",
            "lila mia shonela mia theo.",
            "whau ne kulo haolu lo mia shua.",
            "pheo ri philo melu so shua.",
            "thia lila whepu ralu nai.",
            "mia lila whepu naseme nai.",
            "mia lila thalo tiale nai.",
            "mia lila thalo tiale ma nai.",
            "whekai lao pheralu lepa lo mia mua whomu therilu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_conditionals(self):
        for text in (
            "lu pheralu lepa. lo mia mua whomu therilu.",
            "lu he mia pelare nai. mia whapi.",
            "lu thia mia naphe. mia thia so whaline.",
            "lu thia shelu shelomu. thia mia so naphe.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_coordination(self):
        for text in (
            "mia shea nela sila lothea.",
            "re thia theo sola sheluo.",
            "mia to shua nela shia to whepu.",
            "thia mia po naphe sola mia miso po naphe.",
            "ri nela ta shao sholei. ta shao ri kelai.",
            "mia thia nila thona lao pheralu lepa lo mia mua whomu therilu.",
            "ne kulo nela ra mioru miona to pa theisa hola.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_interjections_vocatives_and_fragments(self):
        for text in (
            "kia.",
            "henoi.",
            "whekai teo.",
            "kona ne sa sulae.",
            "ha philo.",
            "ha whisola lokue.",
            "ne kulo nela mia.",
            "serao melothe.",
            "whu thia kaeli.",
            "whu sulopa ro pilewha miona.",
        ):
            with self.subTest(text=text):
                self.assertValid(text, fragments=True)

    def test_surface_and_lexical_errors(self):
        self.assertInvalid("Mia thia nila.", "PHS001")
        self.assertInvalid("mia thia nila!", "PHS002")
        self.assertInvalid("mia thia zotu.", "PHS003")
        self.assertInvalid("ne shua.", "PHS070")

    def test_predicate_and_modifier_first_errors(self):
        self.assertInvalid("mia haolu to pa.", "PHS070")
        self.assertInvalid("pheralu ruela ka hiso.", "PHS070")
        self.assertInvalid("melu mia to ka siora.", "PHS070")
        self.assertInvalid("thia po mia naphe sola mia po miso naphe.", "PHS102")
        self.assertInvalid("shia ho whomu nai.", "PHS102")
        self.assertInvalid("ha phialu po peloma nai.", "PHS103")
        self.assertInvalid("ha peshiro po ma whelathi nai.", "PHS103")
        self.assertInvalid(
            "ri whetha lonai kolo nai. ri whetha whaleru ma kolo nai.",
            "PHS103",
        )
        self.assertInvalid("pe ma sukaro nai.", "PHS103")
        self.assertInvalid("whonepa to se hiso ka kelu.", "PHS102")
        self.assertInvalid(
            "lu thia mia naphe. mia so thia whaline.",
            "PHS102",
        )
        self.assertInvalid(
            "lu thia shelu shelomu. thia so mia naphe.",
            "PHS102",
        )

    def test_slot_one_errors(self):
        self.assertInvalid("mia ma to nila.", "PHS100")
        self.assertInvalid("mia to so nila.", "PHS101")
        self.assertInvalid("mia ki hu nila.", "PHS101")
        self.assertInvalid("mia ka se nulae.", "PHS101")

    def test_slot_zero_errors(self):
        self.assertInvalid("mia re thia nila.", "PHS052")
        self.assertInvalid("pi su sila towhe nai.", "PHS051")
        self.assertInvalid("pi lu pheralu lepa. lo mia therilu.", "PHS051")
        self.assertInvalid("he mia pelare nai.", "PHS030")
        self.assertInvalid("lu pheralu lepa.", "PHS031")
        # A condition governs the next sentence; more consequences join it.
        self.assertValid("lu pheralu lepa. lo mia so thalo nela lo mia so hola.")
        self.assertValid("lu pheralu lepa sola howheli kema nai. lo mia mua whomu so manolu.")
        self.assertValid("lu pheralu lepa. re thia so shua.")
        self.assertInvalid(
            "lu pheralu lepa. lu howheli kema nai. lo mia mua whomu so manolu.", "PHS030"
        )
        # Inside a frame the pair stands whole, with its period.
        self.assertValid("shia tha lu pheralu lepa. lo mia so thalo tho to haolu.")
        self.assertValid("mia phe lu pheralu lepa. thia so shua pho ma sano.")
        self.assertInvalid("mia theo lila mia shonela.", "PHS061")
        self.assertInvalid("re thia hina nila.", "PHS055")

    def test_coordinator_boundaries(self):
        result = self.assertInvalid("thona mia thia nila.", "PHS054")
        self.assertEqual(["PHS054"], [item.code for item in result.diagnostics])
        result = self.assertInvalid(
            "thona lao pheralu lepa lo mia mua whomu therilu.",
            "PHS054",
        )
        self.assertEqual(["PHS054"], [item.code for item in result.diagnostics])
        self.assertInvalid("mia thia nila thona.", "PHS054")

    def test_complement_errors(self):
        self.assertInvalid("mia tha shia whepu sano.", "PHS022")
        self.assertInvalid("mia tha shia whepu pho sano.", "PHS021")
        self.assertValid("mia phe shia hina rinu pho sano.")
        self.assertInvalid("mia phe re shia rinu pho sano.", "PHS082")
        self.assertInvalid("mia tha re shia to whepu tho sano.", "PHS083")
        self.assertInvalid("mia tha sua to shua tho sano.", "PHS084")
        result = self.assertInvalid("mia sua to shua sano.", "PHS085")
        self.assertEqual(["PHS085"], [item.code for item in result.diagnostics])
        self.assertValid("mia sua shua sano.")
        self.assertInvalid("mia sha kia sho remo.", "PHS081")
        self.assertValid("shia sha mia kumoli nai sho to manushi.")

    def test_a_word_beside_itself_is_reported_and_an_opener_clears_it(self):
        for text, word in (
            ("shia shia lea whomu to nila.", "shia"),
            ("whu naphe naphe howhela.", "naphe"),
            ("mia tha tha shia so ma shua tho po nai tho remo.", "tha"),
            ("mia remo remo.", "remo"),
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [("PHL007", word)])
        for text in (
            "shia miso lea whomu to nila.",
            "whu naphe na naphe howhela.",
            "mia tha si tha shia so ma shua tho po nai tho remo.",
            "mia remo te remo.",
            "whu si whu mia lothea miona to kealo nophi mioru nai.",
            "ne tupiwha na tupiwha nai.",
            "mia lea phao lea tenere ha whomu to lorima.",
            "mia lea melu lea melu to shua.",
        ):
            with self.subTest(text=text):
                result = self.assertValid(text)
                self.assertNotIn("PHL007", [item.code for item in result.advisories])
        # A period ends the sentence, and quoted foreign words are not Phi.
        for text in ("shia sha lia. lia sho to haolu.", "shia she bye bye sho to haolu."):
            with self.subTest(text=text):
                result = self.assertValid(text)
                self.assertNotIn("PHL007", [item.code for item in result.advisories])

    def test_tu_opens_the_subject_and_its_clause(self):
        self.assertValid("si lopia to nila.")
        self.assertValid("pheo melu to kamo si lo mia to nuola.")
        self.assertValid("lao pheralu si ruela whirua nai.")
        self.assertValid("whu si mia nila miona shua.")
        self.assertValid("si phao na lopia lea shelu theo.")
        self.assertValid("lu si pheralu lepa. si lo mia so thalo.")
        self.assertValid("su si lo mia thalo.")
        # The subject is the first phrase of its clause.
        self.assertInvalid("lopia si shelu theo.", "PHS122")
        self.assertInvalid("mua whomu si lopia nai.", "PHS122")
        self.assertInvalid("si lopia si shelu theo.", "PHS122")
        # It needs a subject after it, and a command has none to open.
        self.assertInvalid("si to nila.", "PHS122")
        self.assertInvalid("si na lopia nila.", "PHS122")
        self.assertInvalid("no si lopia shua.", "PHS123")

    def test_hu_opens_the_verb_phrase_in_the_tense_place(self):
        self.assertValid("shia te whelao thumela.")
        self.assertValid("mia whu thia to kealo te theo.")
        self.assertValid("shia te hu theo.")
        self.assertValid("no te whelao thumela.")
        self.assertValid("lila mia shonela si mia te theo.")
        # It takes the place of to or so and heads the stack.
        self.assertInvalid("shia te to theo.", "PHS101")
        self.assertInvalid("shia to te theo.", "PHS101")
        self.assertInvalid("shia hu te theo.", "PHS100")
        self.assertInvalid("te shia thalo.", "PHS102")
        # An adjective before te is an object by the speaker's choice, so the
        # manner advisory that follows to or so stays silent.
        result = self.assertValid("shia whelao te thumela.")
        self.assertEqual([], [item.code for item in result.advisories])
        result = self.assertValid("shia whelao to thumela.")
        self.assertEqual(["PHL001"], [item.code for item in result.advisories])

    def test_a_quotation_directly_before_a_noun_names_it(self):
        self.assertValid("mia sha lumeo sho phelui sano.")
        self.assertValid("sha lumeo sho phelui lumeo reo.")
        self.assertValid("mia ha sha lumeo sho phelui sano.")
        # The noun's clause may still have a speaking verb of its own.
        self.assertValid("shia sha lia sho phelui to haolu.")
        # With no noun after the closer, the verb must be one of speaking.
        self.assertInvalid("mia sha lumeo sho sano.", "PHS081")
        # A describing word between the closer and the noun breaks the link.
        self.assertInvalid("mia sha lumeo sho thiku phelui sano.", "PHS081")
        # The noun does not become the predicate.
        self.assertInvalid("mia sha lumeo sho phelui.", "PHS070")

    def test_she_quotes_words_that_are_not_phi(self):
        self.assertValid("shia she bonjour sho to haolu.")
        self.assertValid("mia she saudade sho phelui ma sano.")
        self.assertValid("mia she croissant sho napa to nuola.")
        # The quoted words keep their own letters and punctuation.
        self.assertValid("shia she Ça va? Très bien. sho to haolu.")
        # A name with no Phi form, and a clock time as someone's words.
        self.assertValid("she Zhang Wei sho miona to shua.")
        self.assertValid("shia she five o'clock sho to haolu.")
        # A she frame may stand inside a Phi quotation.
        self.assertValid("shia sha mia she bonjour sho to hea sho to haolu.")
        # A foreign word is quoted and never used bare.
        self.assertInvalid("mia she croissant sho to nuola.", "PHS081")
        self.assertInvalid("mia she sho napa to nuola.", "PHS086")
        self.assertInvalid("shia she bonjour to haolu.", "PHS022")
        # Outside a frame, a word that is not Phi is still an error.
        self.assertInvalid("mia croissant to nuola.", "PHS003")

    def test_slot_two_and_quantity_errors(self):
        self.assertInvalid("lo ha melu shua.", "PHS111")
        self.assertInvalid("lo ha likori nolika phirae nai.", "PHS111")
        self.assertInvalid("ha ru la mioru peloru nai.", "PHS112")
        self.assertInvalid("mia lo lo whomu nila.", "PHS115")
        self.assertInvalid("lo ri melu shua.", "PHS115")
        self.assertInvalid("theli himo miona shua.", "PHS116")
        self.assertInvalid("nu mu philo mua shemu nai.", "PHS114")
        self.assertInvalid("mia nurako mua whepu.", "PHS121")
        self.assertInvalid("lila mia thoruna sulopa mi sukaro nai.", "PHS060")

    def test_interrogative_position(self):
        for text in (
            "shia misa to whepu.",
            "misa ma sano.",
            "ha whisola lokue misa ru whaora nai.",
            "thia misa tha mokela miona mua ruela po nai tho remo.",
            "mia misa phoe ha shemu thia ma thilou.",
            "whekai misa mia ma sano.",
            "mia ka mo nila.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid(
            "thia tha mokela miona mua ruela po nai tho misa remo.",
            "PHS130",
        )
        self.assertInvalid("thia mua thepalu misa lopia nila.", "PHS130")
        self.assertInvalid("shia to misa whepu.", "PHS130")
        self.assertInvalid("mia mo ka nila.", "PHS113")

    def test_one_gap_per_content_question(self):
        self.assertInvalid("mia sua hina nila.", "PHS056")
        self.assertInvalid("mia phe sua hina to nila pho sano.", "PHS056")
        self.assertValid("sua shua nela shia hina phelu.")
        self.assertValid("mia hina phe shia sua to nila pho remo.")

    def test_every_structured_lexicon_example_parses(self):
        failures = []
        checked = 0
        for source in iter_lexicon_examples(PROJECT_ROOT):
            checked += 1
            result = self.parser.parse(source.text, allow_fragments=False)
            if not result.ok:
                failures.extend(
                    f"{source.label}: {diagnostic.render(result.tokens)}"
                    for diagnostic in result.diagnostics
                )
        self.assertGreater(checked, 1300)
        self.assertEqual([], failures)

    def test_every_asserted_teaching_example_parses(self):
        failures = []
        checked = 0
        for source in iter_markdown_examples(
            PROJECT_ROOT, self.lexicon, ASSERTED_DOC_ROOTS
        ):
            checked += 1
            result = self.parser.parse(
                source.text, allow_fragments=source.allow_fragments
            )
            if not result.ok:
                failures.extend(
                    f"{source.label}: {diagnostic.render(result.tokens)}"
                    for diagnostic in result.diagnostics
                )
        self.assertGreater(checked, 1500)
        self.assertEqual([], failures)

    def test_markdown_detector_includes_lowercase_gloss_blocks(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "sample.md").write_text(
                "```\n"
                "sua hina theama kanu.\n"
                "who what care choose.\n"
                "(Who chooses which care?)\n"
                "```\n",
                encoding="utf-8",
            )
            sources = list(
                iter_markdown_examples(root, self.lexicon, ["sample.md"])
            )

        self.assertEqual(
            ["sua hina theama kanu."],
            [source.text for source in sources],
        )
        self.assertInvalid(sources[0].text, "PHS056")

    def test_docs_only_respects_selected_paths(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(PROJECT_ROOT / "scripts" / "validate_sentences.py"),
                "--docs-only",
                "--paths",
                "manual",
            ],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("0 error(s)", completed.stdout)

    def assertAdvisories(self, text, expected):
        result = self.assertValid(text)
        found = [
            (advisory.code, result.tokens[advisory.token_index].text)
            for advisory in result.advisories
        ]
        self.assertEqual(expected, found, text)

    def test_manner_advisory(self):
        for text, word in (
            ("shia pakiro to whano.", "pakiro"),
            ("shia taleri ro phoa.", "taleri"),
            ("howheli mo kema to whesu.", "kema"),
            ("lo miona ha ru kuewha so nila.", "kuewha"),
            ("shia shena nela thamei to haolu.", "thamei"),
            ("mia tha shia pakiro to whano tho remo.", "pakiro"),
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [("PHL001", word)])

    def test_manner_advisory_stays_quiet(self):
        for text in (
            "shia to pakiro whano.",
            "shia ro taleri phoa.",
            "shia pakiro whano.",
            "shia mioru to nai.",
            "shia serao to kelu.",
            "mia mua whaora to maeli manolu.",
            "mia lo newhu po pilu.",
            "mia whiloru nela kuewha to phaelo.",
            "ne sulae so shua.",
            "mia shea to phaelo.",
            "sileta kerui to loa.",
            "luma kerui ma loa.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])

    def test_adjunct_order_advisory(self):
        for text, word in (
            ("mia soeli nia palu thinu.", "soeli"),
            ("mia ruela mua muila nila.", "ruela"),
            ("lo mia shelu seu melu to loa.", "shelu"),
            ("shia miso mue lona lokue to ka roke.", "miso"),
            ("mia shelu pheo ri philo so theo.", "shelu"),
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [("PHL002", word)])

    def test_adjunct_order_advisory_stays_quiet(self):
        for text in (
            "mia nia palu soeli thinu.",
            "mia mua muila ruela nila.",
            "mia kau silawho whepu.",
            "shia mue lona lokue miso to ka roke.",
            "mia nela thia kau silawho whepu.",
            "thia misa mua thepalu lopia nila.",
            "melu shelu seu lopia loa.",
            "mia lea melu mua whomu nai.",
            "mia pheo ri philo so shua.",
            "mia nosa kau silawho whepu.",
            "lo mia whireo philo kau moriwhe kerime so whepu.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])

    def test_adjunct_order_advisory_after_a_noun_subject(self):
        # After a noun subject the check looks only where a particle opens
        # a new phrase, so a possessed subject is never taken for an object.
        for text, word in (
            ("telo mua howhai ta kolupe phialu kau koshira kolame.", "phialu"),
            ("telo ta kolupe phialu kau koshira kolame.", "phialu"),
            ("lopia lo shelu seu melu loa.", "shelu"),
            ("phao ha napa nia palu thinu.", "napa"),
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [("PHL002", word)])
        for text in (
            "telo mua howhai kau koshira na ta kolupe phialu kolame.",
            "telo theli philo kau koshira whepu.",
            "phao lopia mua whomu shelu theo.",
            "lopia lue phitura phialu kolame.",
            "wheo tha kowhela seu theli whomuri na ri kolupe phialu phanuli tho repora.",
            "ri himo shonui mua koma nai.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])

    def test_adjunct_order_advisory_skips_gapped_relatives(self):
        self.assertAdvisories("whu mia shelu seu loa melu shua.", [])

    def test_quote_period_advisory(self):
        self.assertAdvisories(
            "shia sha kona phewhani. teku whishe to nai. sho to haolu.",
            [("PHL003", "nai")],
        )
        self.assertAdvisories("ne kulo sha lia. mia so shua sho to haolu.", [])
        self.assertAdvisories("sha lu thia shewho nai. thia rohemi ma sone sho to haolu.", [])

    def test_fronted_adjunct_advisory(self):
        for text, word in (
            ("pheo teku shemu lo miona lo mia lo manuwhe to pilu.", "pheo"),
            ("mua nu ta shemu mia meraho to kelu.", "mua"),
            ("mua ha lokue ne kulo to whano.", "mua"),
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [("PHL004", word)])
        for text in (
            "lo miona pheo teku shemu lo mia lo manuwhe to pilu.",
            "mia mua nu ta shemu meraho to kelu.",
            "mua whomu therilu.",
            "no seu mia shua.",
            "pheo ri philo so shua.",
            "pheo teku shemu kau whomu to whepu.",
            "pheo melu to kamo lo mia to haolu.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])

    def test_reflexive_and_reciprocal_beyond_the_object(self):
        for text in (
            "shia miso lea whomu to nila.",
            "shia neo miso to nila.",
            "lo miona riso lea lo remo sheluo.",
            "lo miona lue riso to shonela.",
            "thiku ne tupiwha to nulae.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_advisories_need_a_clean_parse(self):
        result = self.parser.parse("shia pakiro to whano to.", allow_fragments=False)
        self.assertFalse(result.ok)
        self.assertEqual([], result.advisories)

    def test_lint_flag_reports_without_failing(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(PROJECT_ROOT / "scripts" / "validate_sentences.py"),
                "--sentence",
                "shia pakiro to whano.",
            ],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("REVIEW", completed.stdout)
        self.assertIn("PHL001", completed.stdout)
        self.assertIn("Valid Phi utterance.", completed.stdout)

    def test_temporal_relators_take_a_clause_or_a_time_phrase(self):
        for text in (
            "mia pheo ri philo so shua.",
            "melu phoe ri philo to kamo.",
            "lo miona pheo teku shemu shua.",
            "shia pheo laeno thimu to turema.",
            "repha phoe ra thimu mua ra lokue to whano.",
            "mia phoe ha shemu thia to ma thilou.",
            "pheo shia ha to haolu kohura mosha to nai.",
            "pheo ha sherome whepu shia to nulae.",
            "whekai phoe pai ri phoi ri shao ta torua punoki karami to pilu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "pheo thena kohura mosha to nai.",
            "pheo ha sileta to pa kerui loa.",
            "pheo ha mia soli thimu to maeli manolu.",
            "phoe ha mia mawha thimu ru rashowhe to nai.",
            "shia pheo hasumi nurome to ro whilie.",
            "mia pheo shia to whepu.",
            "mia pheo repha la whuero lokue to nila.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS062")

    def test_until_stands_over_a_clause_or_a_noun_phrase(self):
        for text in (
            "tei pheralu to tu lepa lo mia mua whomu to manolu.",
            "tei thia so shua mia so hasi.",
            "tei phao to turema lopia nia whelina to whilie.",
            "lopia tei norawhi whilie.",
            "tei norawhi whilie.",
            "mia tei thia shua so hasi.",
            "melu tei nosa ma kamo.",
            "lopia tei nosa hu nulae.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        # The clause comes first. After the subject, tei takes a noun phrase.
        self.assertInvalid("mia tei thia so shua so hasi.", "PHS101")

    def test_small_word_compositions_parse(self):
        for text in (
            "shia to ture hola.",
            "mia ture lopha rinu.",
            "mia phoe nosa ki nuola.",
            "lopia mua ha whomu to tu menui.",
            "me ko lopia ha shelu po theo.",
            "me ko phao ha shelu ma shelomu.",
            "mia hasumi ma milau thona phialu milau.",
            "li ne samira kau kowhela to ma shua.",
            "whau melu to kamo lo mia to hu nuola.",
            "pheo melu to kamo lo mia pheo mu thimu to whepu.",
            "mia lue ra philo tei nosa shia ma nila.",
            "shai pheralu po lepa lo mia so thalo.",
            "lu pheralu lepa sola ma lepa. lo mia so thalo.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_past_condition_advisory(self):
        self.assertAdvisories(
            "lu phao to turema. lopia siora to kelu.", [("PHL005", "lu")]
        )
        for text in (
            "lu pheralu to lepa. lo mia mua whomu to ro manolu.",
            "lu pheralu lepa. lo mia mua whomu ro manolu.",
            "lu thia mia naphe. mia thia so whaline.",
            "lu he mia to naphe. shia to ma whepu.",
            "pheo phao to turema lopia siora to kelu.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])

    def test_object_particle_opens_the_object_phrase(self):
        for text in (
            "phao na lopia lea shelu theo.",
            "phao lea lopia na shelu theo.",
            "na lopia to nila.",
            "whu na mia nila miona shua.",
            "phao lopia na shelu ka theo.",
            "mia na me lopia shelu to theo.",
            "shia na whelao thumela.",
            "mia seu melu na shelu to loa.",
            "mia na tha shia shua tho sano.",
            # na opens the complement of nai or kelu (canon, extended 2026-12-07).
            "mia lea phao na telo nai.",
            "mia na phao lea telo nai.",
            "shia lea mirae na palowhe kerou to nai.",
            "mia lea melu na wherule to kelu.",
            "mia norola na hiso ka kelu.",
            "na telo nai.",
            "mia lea phao na wherule nai.",
            # The causative seam: a clause of its own, or na on the one made to act.
            "phao tha lopia melu na shelu theo tho pilewha.",
            "phao lopia tha melu na sulai kelu tho to pilewha.",
            "wheo na melu lopia ka nulae.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text, code in (
            ("mia me na shelu theo.", "PHS111"),
            ("mia na shelu seu melu to loa.", "PHS118"),
            ("mia mua na whomu nulae.", "PHS118"),
            ("mia na shelu na norola phelu.", "PHS118"),
            ("mia na to nila.", "PHS118"),
            ("mia to na shelu theo.", "PHS118"),
            ("mia na mua whomu nai.", "PHS118"),
            ("mia na to nai.", "PHS118"),
            ("mia lea phao na telo na wherule nai.", "PHS118"),
            ("na shelu se theo.", "PHS119"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)

    def test_the_other_pronoun_stands_wherever_shia_stands(self):
        for text in (
            "wheo seu lopia to haolu. hia to hola.",
            "shia hia lea whomu to nila.",
            "shia na hia to naphe.",
            "shia roa hia to pa rato.",
            "lo hia to whepu.",
            "shia tha ne lopia hia phelona tho to sano.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_a_lone_deictic_is_a_whole_phrase(self):
        for text in (
            "ha to whepu.",
            "lo ha to whepu.",
            "lo ra mua whomu to nai.",
            "ha na lopia to nila.",
            "lo ha na lopia nila.",
            "ne tupiwha na ha to nila.",
            "ha ra to nila.",
            "ra me lopia to nila.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text, code in (
            ("lo ha melu to whepu.", "PHS111"),
            ("me na lopia nila.", "PHS111"),
            ("mia na to nila.", "PHS118"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)

    def test_the_bare_plural_stands_before_a_complement_and_after_an_opener(self):
        # Canon, Slot 2 nests: lo ha and lo ra stand alone as noun phrases.
        for text in (
            "lo ha mioru nai.",
            "lo ha towhe nai.",
            "lo ha reshi shua.",
            "mia na lo ha nila.",
            "si lo ha to shua.",
            "me lo ha to shua.",
            "li lo ra to shua.",
            "su lo mia lo ha ru thape.",
            "su lo mia na lo ha ru thape.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text, code in (
            ("lo ha mioru peloru nai.", "PHS111"),
            ("lo ha shelu nai.", "PHS111"),
            ("mia na lo ha shelu nila.", "PHS111"),
            ("mia me na lo ha nila.", "PHS111"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)

    def test_manner_before_kelu_with_any_subject(self):
        # Canon, The complement stands before the Slot 1 stack.
        for text in (
            "shia serao to reshi kelu.",
            "lopia serao to reshi kelu.",
            "ne sulae serao to reshi kelu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("shia to reshi kelu.", "PHS104")

    def test_a_quotation_inside_a_relative_clause_answers_to_its_verb(self):
        for text in (
            "whu sha lia sho to haolu miona shua.",
            "mia whu sha lia sho to haolu miona nila.",
            "whu she bonjour sho to haolu miona shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("mia sha lia sho nila.", "PHS081")

    def test_a_time_phrase_may_have_an_owner(self):
        # Canon, Temporal distance, widened 2026-12-10.
        for text in (
            "mia pheo mia lea lopia thimu to whepu.",
            "mia pheo thia lea holia so shua.",
            "mia pheo wheo lea holia so shua.",
            "mia pheo ne sulae lea holia so shua.",
            "mia pheo ne samira lea holia so shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in ("mia pheo nurome so shua.", "mia pheo ha so shua.",
                     "mia pheo thia holia so shua.", "mia pheo ne samira holia so shua."):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS062")

    def test_ku_after_the_stranded_preposition_of_a_relative_clause(self):
        # Canon, Oblique relative gaps, extended 2026-12-10.
        for text in (
            "whu mia roe na wholea kati kiru tisole nai.",
            "whu mia seu na shelu to loa miona shua.",
            "whu mia roe wholea kati kiru tisole nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("mia roe na wholea kati.", "PHS118")

    def test_the_degree_of_a_comparison(self):
        # Canon, Slot 2 nests: ru mo and la mo are fixed pairs.
        for text in (
            "shia ru mo whelao nai.",
            "ha shiro la mo whalo nai.",
            "shiro sheo whomu ru mo raelu nai.",
            "ha thepalu mo ko mioru nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "shia pe mo whelao nai.",
            "shia mi mo whelao nai.",
            "shia mo ru whelao nai.",
            "shia ru la whelao nai.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS112")

    def test_no_evidential_where_nothing_is_claimed(self):
        # Canon, Whose source an evidential names.
        for text in (
            "no shelu hi theo.",
            "pi no thia ti shua.",
            "su shia hi shua.",
            "lila mia ke shonela mia theo.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS124")
        for text in (
            "lu shia to ke whepu. mia so manolu.",
            "re shia to hi whepu.",
            "mia phe shia to hi whepu pho to thilou.",
            "lila mia tha shia to ke whepu tho sano mia theo.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_a_command_may_speak_the_one_addressed(self):
        for text in ("no thia theo.", "no lo thia whepu.", "pi no lo thia shua."):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("no si thia theo.", "PHS123")

    def test_the_modal_adjective_frame_takes_nai_or_kelu(self):
        for text in (
            "mia lila theo tiale kelu.",
            "thia lila whepu ralu to kelu.",
            "mia lila thalo tiale to ro nai.",
            "mia lopia lila nulae tiale ka nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("mia lila theo mioru kelu.", "PHS061")

    def test_tha_holds_a_statement_only(self):
        for text in (
            "shia tha no whepu tho to haolu.",
            "shia tha su sila towhe nai tho to haolu.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS087")
        for text in (
            "shia sha no whepu sho to haolu.",
            "shia tha mia ku whepu tho to haolu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_a_quotation_may_name_an_event_noun(self):
        for text in (
            "mia sha lia sho remo phelu.",
            "mia sha shea sho thekiro to nila.",
            "shia sha shea sho haolu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("mia sha lia sho nila.", "PHS081")

    def test_a_condition_governs_a_sentence_and_not_a_call(self):
        for text in (
            "lu pheralu lepa. kona melu.",
            "lu pheralu lepa. lia.",
            "lu pheralu lepa. kona melu. no whepu.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS031")
        self.assertValid("kona melu. lu pheralu lepa. no whepu.")

    def test_an_object_on_an_intransitive_verb_is_advised(self):
        self.assertAdvisories("mia na lopia nulae.", [("PHL006", "na")])
        self.assertAdvisories("lopia to se nulae.", [("PHL006", "se")])
        self.assertAdvisories("mia na lopia ka nulae.", [])
        self.assertAdvisories("mia na lopia nila.", [])
        self.assertAdvisories("wholea to se thape.", [])

    def test_a_marked_object_is_not_a_manner_candidate(self):
        self.assertAdvisories("shia whelao to thumela.", [("PHL001", "whelao")])
        self.assertAdvisories("shia na whelao to thumela.", [])

    def test_also_and_only_stand_outside_the_slot_one_block(self):
        for text in (
            "shia me to pa nulae.",
            "ne kalora li to seniku.",
            "mia me shua.",
            "shia to ru noeli haolu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in ("shia to me nulae.", "ne kalora to li seniku."):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS106")

    def test_a_command_carries_no_tense(self):
        for text in ("no so whepu.", "no to whepu.", "pi no so shua."):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS125")

    def test_a_feeling_of_ones_own_is_not_witnessed(self):
        for text in (
            "mia na siora phaelo.",
            "mia kipona ke phaelo.",
            "mia kipona ti phaelo.",
            "shia kipona hi phaelo.",
            "re shia kipona hi phaelo.",
            "re thia kipona phaelo.",
            "ne sulae tha mia kipona hi phaelo tho to haolu.",
            "mia pheralu to hi nila.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "mia kipona hi phaelo.",
            "mia na siora hi phaelo.",
            "lo mia kipona to hi phaelo.",
            "si mia kipona hi phaelo.",
            "re thia kipona hi phaelo.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS145")

    def test_a_wish_carries_no_tense(self):
        for text in (
            "su shea shua.",
            "su pheralu pheo teku shemu lepa.",
            "su pheralu tu lepa.",
            "su pheralu ma lepa.",
            "su whu mia to nila miona towhe nai.",
            "su mia tha shia to shua tho sano.",
            "su lao pheralu to lepa lo shiro thuroa.",
            # a wish about the past is pula with a tensed frame
            "mia tha mia to whepu tho pula.",
            "mia tha pheralu to ma lepa tho pula.",
            "lu he mia to whepu. mo whelao nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "su mia to whepu.",
            "su pheralu so lepa.",
            "su shia shelu theo nela so whepu.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS125")
        for text in (
            "no hu theo.",
            "no te whepu.",
            "no pheo teku shemu whepu.",
            "shia sha no whepu sho to haolu.",
            "no shia tha mia to whepu tho shane.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_focus_does_not_stand_before_the_comparative(self):
        self.assertInvalid("ha ko mo whalo nai.", "PHS126")
        for text in (
            "ha mo ko whalo nai.",
            "ha ru mo whalo nai.",
            "ha ko lohau sheo ra lohau mo whalo nai.",
            "me ko lopia ha shelu po theo.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_wordings_of_the_remaining_edges_parse(self):
        for text in (
            "whu na whu mia to nila lohau phelu miona shua.",
            "mia sha lia sho phelui nela sha mea sho phelui to thekiro.",
            "mia shao themo whiru phelu.",
            "wheo seu lopia to haolu. pheo hia to hola wheo to whepu.",
            "mia sheo thia lopia lothea na lopia mo lothea.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_shapes_canon_bars_are_refused(self):
        refused = {
            "lila mia to shonela mia theo.": "PHS132",
            "miso shua.": "PHS133",
            "riso shua.": "PHS133",
            "miso lea whomu whalo nai.": "PHS133",
            "lo miona lo riso remo sheluo.": "PHS133",
            "li ta lopia shua.": "PHS134",
            "mia lipha nila.": "PHS135",
            "himo melu shua.": "PHS135",
            "misa thia nulae.": "PHS136",
            "mia ko ri shelu rinu.": "PHS111",
        }
        for text, code in refused.items():
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text in (
            "whu si mia nulae miona shua.",
            "whu si mia na shelu loa miona shua.",
        ):
            with self.subTest(text=text):
                self.assertFalse(self.parser.parse(text).ok)
        for text in (
            "lila mia shonela mia theo.",
            "shia miso lea whomu to nila.",
            "no miso sawha.",
            "whu miso sawha miona shua.",
            "shia tha na miso lea whethalu whori tho to hi mesatu.",
            "lo miona riso lea lo remo sheluo.",
            "li shia sano.",
            "li nosa mia theo.",
            "mia ri himo melu nila.",
            "thia ria nophe torua phelu.",
            "mia shao themo whiru phelu.",
            "thia misa nulae.",
            "misa thia nila.",
            "mia ri ko shelu rinu.",
            "whu si mia nila miona shua.",
            "whu si mia mua to thalo shelira mioru nai.",
            "whu mia roe na wholea kati kiru tisole nai.",
            "kona ni moli. mia thia lothea.",
            "ne sa samira shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_the_remaining_bars_are_enforced(self):
        refused = {
            "mia mu shao torua phelu.": "PHS117",
            "nu ri ta lopia shua.": "PHS117",
            "ta shao ri ta shao sharoi.": "PHS117",
            "pheralu so hi lepa.": "PHS138",
            "mia riso lothea.": "PHS139",
            "shia riso whomu to nila.": "PHS139",
            "mia kipona nai.": "PHS140",
            "ne sulae nuhe nai.": "PHS140",
            "thia sukima to nai.": "PHS140",
        }
        for text, code in refused.items():
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text in (
            "ta phoi nela ta shao sharoi.",
            "mia ri phoi ta shao torua phelu.",
            "mia shao themo whiru phelu.",
            "ri rei ri lau ri phoi ri shao ri miona shua.",
            "pheralu so ho lepa.",
            "pheralu to hi lepa.",
            "lo mia riso lothea.",
            "mia nela thia riso lothea.",
            "lo miona riso lea lo remo sheluo.",
            "mia kipona phaelo.",
            "kipona nai.",
            "ha kipona nai.",
            "mia shea nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertIn("kipona", self.lexicon.felt_nouns)
        self.assertNotIn("shea", self.lexicon.felt_nouns)
        self.assertNotIn("horuma", self.lexicon.felt_nouns)

    def test_a_noun_after_a_fronted_time_phrase_is_advised(self):
        self.assertAdvisories("tei norawhi lopia whilie.", [("PHL004", "tei")])
        self.assertAdvisories("lopia tei norawhi whilie.", [])
        self.assertAdvisories("mua whomu therilu.", [])

    def test_a_pronoun_after_a_noun_before_an_intransitive_verb_is_advised(self):
        self.assertAdvisories("lopia mia nulae.", [("PHL006", "mia")])
        self.assertAdvisories("lopia seu mia hola.", [])
        self.assertAdvisories("lo mia nulae.", [])
        # a pronoun after an adjunct is the subject, not a second phrase
        self.assertAdvisories("whekai mua thaeso mia ma nulae.", [("PHL004", "mua")])

    def test_a_quotation_before_its_noun_is_a_phrase(self):
        for text in (
            "sha shea sho phelui.",
            "ha sha lumeo sho phelui.",
            "she saudade sho phelui.",
            "sha mia to whepu sho phelui.",
        ):
            with self.subTest(text=text):
                self.assertValid(text, fragments=True)
        # outside fragment mode the phrase is not a sentence
        self.assertInvalid("sha shea sho phelui.", "PHS070")
        # a verb after the closer is a clause, not a named noun
        for text in ("sha lia sho remo.", "sha shea sho to phelui."):
            with self.subTest(text=text):
                self.assertFalse(
                    self.parser.parse(text, allow_fragments=True).ok
                )

    def test_a_sentence_frame_reaches_past_a_split(self):
        # A command, a wish, or a question frames its whole sentence: both
        # halves of a coordination and the main clause after fronted
        # material keep its bars and its exemptions.
        for text, code in (
            ("no pheo teku shemu so whepu.", "PHS125"),
            ("no so whepu nela shelu theo.", "PHS125"),
            ("no shelu theo nela so whepu.", "PHS125"),
            ("no lao pheralu lepa so manolu.", "PHS125"),
            ("no shelu theo nela hi whepu.", "PHS124"),
            ("su shia shua nela ke hola.", "PHS124"),
            ("no shelu theo nela si thia whepu.", "PHS123"),
            ("re thia hina nila nela shia whepu.", "PHS055"),
            ("re lao pheralu lepa thia kua whepu.", "PHS055"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text in (
            "no pheo teku shemu whepu.",
            "no pheo teku shemu miso sawha.",
            "no whau mia nulae miso sawha.",
            "no melu ma naphe thona miso naphe.",
            "no pheo melu to kamo whepu.",
            "re thia shua nela shia whepu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_a_barred_clause_is_not_rescued_as_a_noun_phrase(self):
        # Under lao or shai a clause that canon bars stays barred, and the
        # report names its fault and not the relator.
        for text, code in (
            ("lao mia ma to nila thia whepu.", "PHS100"),
            ("shai pheralu so hi lepa mia so thalo.", "PHS138"),
            ("lao mia to so whepu thia manolu.", "PHS101"),
            ("lao mia ta ri shelu phelu thia whepu.", "PHS117"),
            ("lao mia riso lothea thia whepu.", "PHS139"),
            ("lao mia kipona nai thia whepu.", "PHS140"),
            ("lao misa thia nulae mia whepu.", "PHS136"),
            ("lao mia sua hina nila thia whepu.", "PHS056"),
            ("lao ha lohau ko mo whalo nai mia whepu.", "PHS126"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text in (
            "lao pheralu lepa mia manolu.",
            "lao pheralu mia manolu.",
            "shai pheralu lo peloru thuroa.",
            "lao whalo lohau mia whepu.",
            "lao thia shua mia siora nai.",
            "shai laeno thalo mia ma shua.",
            "lao whu to shua miona mia whepu.",
            # a wrong split that fails does not hide the right one
            "pheo teku shemu lo mia mua kamo lokue me to nai.",
            "pheo teku shemu lo mia mua whu thue ha lokue whepu whalo ruela to whepu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertAdvisories("lao whalo lohau mia whepu.", [])

    def test_a_clause_after_a_coordinator_may_share_its_subject(self):
        for text in (
            "shia to shua nela miso lea whomu to nila.",
            "shia melu ma theomi thona miso theomi.",
            "lo lopia to whilie nela riso to naphe.",
            "mia hasumi ma milau thona phialu milau.",
            "mia lopia nela miso lothea.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        # with a verb that takes no object the word would be the subject,
        # and the fault of the second clause is the one reported
        for text in ("mia shua nela riso whepu.", "mia theo nela miso nulae."):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS133")
        result = self.parser.parse("mia to shua nela riso to whepu.")
        self.assertEqual({"PHS133"}, {item.code for item in result.diagnostics})

    def test_phrase_checks_run_wherever_a_phrase_stands(self):
        for text, code in (
            ("pheo ta ri philo so shua.", "PHS117"),
            ("pheo li ri philo so shua.", "PHS134"),
            ("pheo nophe philo so shua.", "PHS135"),
            ("lao ta ri lopia mia manolu.", "PHS117"),
            ("lao himo lopia mia manolu.", "PHS135"),
            ("kona ta ri melu.", "PHS117"),
            ("kona himo melu.", "PHS135"),
            ("kona to melu.", "PHS041"),
            ("kona mua melu.", "PHS041"),
            ("mia ko shao shelu phelu.", "PHS111"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text, code in (
            ("ta ri lopia.", "PHS117"),
            ("himo melu.", "PHS135"),
            ("li ta lopia.", "PHS134"),
        ):
            with self.subTest(text=text):
                result = self.parser.parse(text, allow_fragments=True)
                self.assertIn(code, {item.code for item in result.diagnostics})
        for text in ("kona ni moli.", "kona ne sulae.", "kona melu.", "kona whelao melu."):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in ("ri himo shonui.", "mua whomu.", "lo ha.", "lo ra."):
            with self.subTest(text=text):
                self.assertValid(text, fragments=True)

    def test_a_relative_clause_in_a_purpose_clause_keeps_its_tense(self):
        self.assertValid("lila mia whu thia to kealo shelu theo mia so shua.")
        self.assertValid("lila mia tha shia to whepu tho sano mia theo.")
        self.assertInvalid("lila mia to shonela mia to theo.", "PHS132")

    def test_the_canon_bars_see_past_one_more_word(self):
        for text, code in (
            ("mia na kipona nai.", "PHS140"),
            ("mia ru nuhe nai.", "PHS140"),
            ("lo mia kipona nai.", "PHS140"),
            ("ne sulae nuhe nai.", "PHS140"),
            ("misa lo mia whepu.", "PHS136"),
            ("misa ne sulae ma shua.", "PHS136"),
            ("misa ha lopia nulae.", "PHS136"),
            ("misa lopia nulae.", "PHS136"),
            ("shia nosa riso lothea.", "PHS139"),
            ("shia theula thimu riso lothea.", "PHS139"),
            ("no thia riso naphe.", "PHS139"),
            ("li miso shua.", "PHS133"),
            ("ha miso shua.", "PHS133"),
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, code)
        for text in (
            # there is pain, with or without an opener or a plural
            "kipona nai.",
            "si kipona nai.",
            "lo kipona nai.",
            "lo nuhe mua mia nai.",
            "thia shea ho nai.",
            # an adjunct after misa, with the subject unsaid
            "misa nosa nulae.",
            "misa sherome thalo.",
            "misa ha sherome ma nulae.",
            "misa mua whomu manolu.",
            "misa reshi thalo.",
            "thia misa nosa nulae.",
            # several are commanded with lo thia
            "lo mia riso lothea.",
            "no lo thia riso naphe.",
            # a stranded preposition before another adjunct
            "whu si mia nua melu mua to thalo shelira mioru nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_joined_quotations_are_a_phrase(self):
        for text in (
            "sha lia sho phelui nela sha mea sho phelui.",
            "mioru sha lia sho phelui.",
        ):
            with self.subTest(text=text):
                self.assertValid(text, fragments=True)
        # a describer or a name after the closer breaks the link
        for text in ("sha lia sho mioru phelui.", "sha lia sho ne lopia."):
            with self.subTest(text=text):
                self.assertFalse(self.parser.parse(text, allow_fragments=True).ok)

    def test_the_fronted_phrase_advisory_stays_quiet(self):
        # a command's subject is the one addressed
        for text in (
            "no mua sherome shelu theo.",
            "pi no sui kelua hasumi milau.",
            "no pheo teku shemu miso sawha.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])
        # a second time noun belongs to the phrase, and a noun for a person
        # is not a time
        for text in (
            "mua mia lea lopia thimu mua ha whomu to menui.",
            "sui sherome mosha nulae.",
        ):
            with self.subTest(text=text):
                self.assertAdvisories(text, [])
        self.assertAdvisories("tei norawhi lopia whilie.", [("PHL004", "tei")])

    def test_a_statement_frame_holds_one_statement(self):
        for text in (
            "shia tha pheralu so lepa. lo mia so thalo tho to haolu.",
            "mia phe shia to whepu. hia to manolu pho ma sano.",
            "thiku ne tupiwha tha hoi. lo mia so whepu tho to remo.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS141")
        for text in (
            "shia tha pheralu so lepa nela lo mia so thalo tho to haolu.",
            # the lu pair stands whole inside a frame
            "shia tha lu pheralu lepa. lo mia so thalo tho to haolu.",
            "mia phe lu pheralu lepa. shia so shua pho ma sano.",
            # several sentences are quoted, before a verb or the noun named
            "shia sha pheralu so lepa. lo mia so thalo sho to haolu.",
            "mia sha lia. mia so shua sho remo to phelu.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_ku_opens_what_a_passive_causative_keeps(self):
        for text in (
            "lopia na shelu se ka theo.",
            "ne lopia na ralu to se ka kelu.",
            "lopia shelu se ka theo.",
            "lopia se ka nulae.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        # a plain passive has made its object the subject
        self.assertInvalid("shelu na lopia se theo.", "PHS119")

    def test_a_command_takes_no_modal(self):
        for text in (
            "no ma whepu.",
            "no wheshoru ma phaelo.",
            "no lopia ka nulae.",
            "no tu thilou.",
            "thia po whepu.",
            "thia lila whepu ralu nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "no po whepu.",
            "no ku whepu.",
            "no shelu theo nela po whepu.",
            "pi no ku shua.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS142")

    def test_a_prepositional_phrase_stays_outside_the_noun_phrase(self):
        for text in (
            "lo whu pai sila nai keiro mioru nai.",
            "lo noshi keiro mioru nai.",
            "mia mua whomu shelu theo.",
            "ha ri mua whomu nai.",
            "soli mua whomu nai.",
            "mia whuo soliru liona ma lothea.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "lo pai sila keiro mioru nai.",
            "mia lo mua whomu shelu theo.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS143")

    def test_a_relative_clause_with_its_own_subject_leaves_a_role(self):
        for text in (
            "whu thalo miona ha nai.",
            "whu mia seu hasi miona ha nai.",
            "whu nosa shua miona ha nai.",
            "whu mua shelira thalo miona ha nai.",
            "whu mia mua thalo shelira whalo nai.",
            "whu lo lopia nia thalo ruela mioru nai.",
            "whu shia nai whomu thiku nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "whu lopia hasi miona ha nai.",
            "whu mia thalo shelira whalo nai.",
            "whu lo lopia thalo ruela mioru nai.",
            "whu si lopia hasi miona ha nai.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS137")

    def test_a_stranded_preposition_is_the_last_adjunct(self):
        for text in (
            "mia whu mia mua to thalo shelira lothea.",
            "whu mia roe na wholea kati kiru serao nai.",
            "whu si mia nua melu mua to thalo shelira mioru nai.",
            "whu phenori seu miona mua na karami loa punoa whalo nai.",
            "whu lo miona na mo sukima ka phaelo keiro whalo nai.",
            "mia lue phou shoeka shua.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "whu si mia mua nua melu to thalo shelira mioru nai.",
            "whu phenori mua seu miona na karami loa punoa whalo nai.",
            "whu mia na shelu theo miona ha nai.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS137")

    def test_a_frame_before_nai_stands_with_no_subject(self):
        for text in (
            "tha pheralu ma lepa tho po nai.",
            "mua nosa tha pheralu ma lepa tho po nai.",
            "mia tha si tha shia so ma shua tho po nai tho remo.",
            "ha na tha lo sila liona tho porua nai.",
            "mia tha pheralu so lepa tho sano.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "ha porua tha lo sila liona tho nai.",
            "shia tha pheralu so lepa tho ma nai.",
            "si ha porua phe lo sila liona pho nai.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS144")

    def test_describers_stand_after_the_clause_and_stack(self):
        for text, code in (
            ("mioru whu mia to nila peloru ha nai.", "PHL008"),
            ("whalo nela theru whomu ha nai.", "PHL009"),
            ("whalo nela ru theru whomu ha nai.", "PHL009"),
        ):
            with self.subTest(text=text):
                result = self.assertValid(text)
                self.assertIn(code, [item.code for item in result.advisories])
        for text in (
            "whu mia to nila mioru peloru ha nai.",
            "whalo theru whomu ha nai.",
            "shiro mioru nela whalo nai.",
            "shia rashowhe nela kesu nai.",
            "mia na lopia to ka sheramu whepu.",
            "nu ri keiro na mawha soliru liona nai.",
            "ha moenu whu se nila senalu mioru nai.",
            "shia me tha pheralu so lepa tho sano.",
            "mia roe kiru nela suro na wholea kati.",
            "shia li whirona po nai.",
        ):
            with self.subTest(text=text):
                result = self.assertValid(text)
                codes = [item.code for item in result.advisories]
                self.assertNotIn("PHL008", codes)
                self.assertNotIn("PHL009", codes)

    def test_the_rarer_edges_each_have_one_rule(self):
        valid = (
            # riso has a subject that is said plural
            "lo miona riso lothea.",
            "ri miona riso lothea.",
            "ta shao miona riso lothea.",
            "sheloi miona riso lothea.",
            "phao nela lopia riso lothea.",
            "mia lo melu riso lothea.",
            "lo miona lue riso to shonela.",
            "mia tha lo lopia na riso nila tho pilewha.",
            # a feeling begins with pa phaelo, and shea is a condition too
            "mia kipona pa phaelo.",
            "mia shea kelu.",
            "ne siora kipona whalo nai.",
            "phao kipona nai.",
            # focus goes on the thing compared or counted
            "ha ru mo whelao nai.",
            "sheloi ko miona shua.",
            "thia ria shelu phelu.",
            # a count or a quantifier may stand with no noun
            "ha ri shua.",
            "soli shua.",
            "ri himo shua.",
            "mia li ha ri shelu theo.",
            # under ka the head of a relative clause still has a role
            "whu mia ka nulae lopia ha nai.",
            "whu lopia na shelu ka theo phao ha nai.",
            "whu si phao na shelu ka theo lopia ha nai.",
            # te opens the verb phrase after a stranded preposition
            "whu mia mua te sheramu thalo shelira whalo nai.",
            # a quotation names an event noun, and a question frame holds a question
            "sha lia sho remo whelao nai.",
            "mia phe shia so shua pho to thilou.",
            "misa thia nila.",
            "lila mia tei pheralu lea lumae mua whomu manolu mia nuola pilewha.",
        )
        for text in valid:
            with self.subTest(text=text):
                self.assertValid(text)
        invalid = (
            ("miona riso lothea.", "PHS139"),
            ("sila riso panoru.", "PHS139"),
            ("shia melu riso lothea.", "PHS139"),
            ("ta miona riso lothea.", "PHS139"),
            ("mia kipona kelu.", "PHS140"),
            ("ne siora kipona kelu.", "PHS140"),
            ("ha ko ru mo whelao nai.", "PHS126"),
            ("ha ko la mo whelao nai.", "PHS126"),
            ("ko sheloi miona shua.", "PHS111"),
            ("lo miona ko sheloi nai.", "PHS111"),
            ("thia ko ria shelu phelu.", "PHS111"),
            ("mia phe no whepu pho to thilou.", "PHS087"),
            ("mia phe su shia shua pho to thilou.", "PHS087"),
            ("shia tha lu pheralu lepa. no whepu tho to haolu.", "PHS087"),
            ("mia whu so hi shua miona to nila.", "PHS138"),
            ("whu mia mua sheramu thalo shelira whalo nai.", "PHS137"),
            ("lila mia tei pheralu to tu lepa mua whomu manolu mia nuola pilewha.", "PHS132"),
            ("himo shua.", "PHS135"),
            ("mia li ri shelu theo.", "PHS134"),
        )
        for text, code in invalid:
            with self.subTest(text=text):
                self.assertInvalid(text, code)

    def test_a_frame_before_a_noun_gives_its_content(self):
        for text in (
            "mia tha pheralu so lepa tho sukima phaelo.",
            "mia phe shia so shua pho remo phelu.",
            "lo mia tha lo shia henoi ma nai tho sherewha ma panoru.",
            "mia tha pheralu so lepa tho sano.",
            "mia napa nuola nela me lureko nuola.",
            "lo phirae keli nela lo phirae norae mioru nai.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)

    def test_a_call_is_an_utterance_of_its_own(self):
        for text in (
            "kona melu. re thia towhe nai.",
            "kona ne kulo. whekai mia to nila.",
            # a call may end in the noun of an event
            "kona nulo sano.",
        ):
            with self.subTest(text=text):
                self.assertValid(text)
        for text in (
            "whekai kona ne kulo mia to nila.",
            "no whekai kona ne kulo ha nophi halemu.",
        ):
            with self.subTest(text=text):
                self.assertInvalid(text, "PHS041")

    def test_peace_is_a_condition_as_well_as_a_feeling(self):
        for text in ("re thia shea nai.", "su sila shea nai.", "mia shea phaelo."):
            with self.subTest(text=text):
                self.assertValid(text)
        self.assertInvalid("mia nuhe nai.", "PHS140")

    def test_sentence_cli_fragment_mode(self):
        command = [
            sys.executable,
            str(PROJECT_ROOT / "scripts" / "validate_sentences.py"),
            "--sentence",
            "henoi.",
        ]
        complete = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(1, complete.returncode, complete.stdout + complete.stderr)
        self.assertIn("PHS070", complete.stdout)

        fragment = subprocess.run(
            [*command, "--fragment"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, fragment.returncode, fragment.stdout + fragment.stderr)
        self.assertIn("Valid Phi utterance.", fragment.stdout)


if __name__ == "__main__":
    unittest.main()
