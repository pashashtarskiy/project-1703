"""Characterization of AIMMS 3a9fcc4. Observed behavior is not a normative rule."""
import unittest, copy, json
from pathlib import Path
import aimms

def example(name='minimal'):
    return aimms.loads((Path(__file__).parent / 'examples' / (name+'.json')).read_bytes())

class Review(unittest.TestCase):
    def test_nested_keys(self):
        for raw in (b'{"works":[{"id":"work-01","id":"work-02"}]}',
                    b'{"contributions":[{"neurointerface":{"uses":[{"role":"a","role":"b"}]}}]}'):
            with self.assertRaises(ValueError):
                aimms.parse(raw)

    def test_bytes(self):
        b = aimms.dumps(example()).ljust(2_000_000)
        self.assertEqual(aimms.loads(b), example())
        with self.assertRaises(ValueError):
            aimms.loads(b+b' ')

    def test_revision(self):
        for v in (True, False, 0, 2147483648):
            with self.assertRaises(ValueError):
                aimms.validate(dict(example(), revision=v))
        for v in (1, 2147483647):
            aimms.validate(dict(example(), revision=v))

    def test_ids(self):
        for suffix in ('0','00','123456','1234567','main'):
            d=example()
            d['works'][0]['id']=d['contributions'][0]['target']='work-'+suffix
            if suffix in ('00','123456'):
                aimms.validate(d)
            else:
                with self.assertRaises(ValueError):
                    aimms.validate(d)

    def test_legacy(self):
        xml=b'<TrackMetadata><AI_Music_Metadata/></TrackMetadata>'
        for raw in (xml,b'<?xml version="1.0" encoding="UTF-8"?>'+xml):
            self.assertEqual(aimms.inspect_v1(raw)['form'],'technical-xml')
        for raw in (b'\xef\xbb\xbf'+xml,xml.replace(b'/>',b' artist="A &amp; B"/>'),
                    b'{"format":"other","ai_music_metadata":{}}'):
            with self.assertRaises(ValueError):
                aimms.inspect_v1(raw)

    def test_scope(self):
        d=example()
        d['works'][0]['neurointerface']=dict(status='used',declared_by='actor-01')
        d['contributions'][0]['neurointerface']=dict(status='not_used')
        aimms.validate(d)
        d['works'][0]['neurointerface']['status']='not_used'
        d['contributions'][0]['neurointerface']['status']='used'
        with self.assertRaises(ValueError):
            aimms.validate(d)

    def test_unreferenced(self):
        d=example()
        d['works'].append(dict(id='work-02'))
        d['recordings']=[dict(id='recording-01',works=['work-01'])]
        aimms.validate(d)

    def test_similar_parts(self):
        d=example()
        d['contributions'].append(dict(d['contributions'][0],id='part-02'))
        aimms.validate(d)

    def test_repeated_roles(self):
        d=example()
        d['contributions'][0]['neurointerface']=dict(status='used',uses=[dict(role='performance')]*2)
        aimms.validate(d)

    def test_reexport(self):
        d=example('selected')
        old=copy.deepcopy(d)
        expected=copy.deepcopy(d)
        for row in expected['works']+expected['contributions']:
            row.pop('neurointerface',None)
        self.assertNotEqual(d,expected)
        self.assertEqual(aimms.project(d),expected)
        self.assertEqual(d,old)

    def test_revision_interoperability(self):
        try:
            from jsonschema import Draft202012Validator
        except ImportError:
            self.skipTest("Optional jsonschema required for schema comparison")
        v=Draft202012Validator(aimms.SCHEMA)
        for literal in ('1.0','1e0'):
            raw=json.dumps(example()).replace('"revision": 1','"revision": '+literal).encode()
            doc=json.loads(raw)
            self.assertIs(type(doc['revision']),float)
            v.validate(doc)
            with self.assertRaises(ValueError):
                aimms.loads(raw)
