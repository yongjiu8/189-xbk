import base64

import ddddocr
import flask
from flask import request
from flask_cors import CORS

api = flask.Flask(__name__)
CORS(api)


@api.route('/nomalImg', methods=['post'])
def nomalImg():
    try:
        img = request.form['img']
        img = img.split(',')[1]
        set_ranges = request.form['ranges']
        type = request.form['type']
        imgByte = base64.b64decode(img)
        if type == '189':
            result = ocr189.classification(imgByte)
            return result
        if set_ranges is not None and set_ranges != '':
            ocr.set_ranges(set_ranges)
            result = ocr.classification(imgByte, probability=True)
            s = ""
            for i in result['probability']:
                s += result['charsets'][i.index(max(i))]
            return s
        else:
            result = ocr.classification(imgByte)
        return result
    except Exception as e:
        return str(e)



if __name__ == '__main__':
    ocr = ddddocr.DdddOcr()
    ocr189 = ddddocr.DdddOcr(det=False, ocr=False,
                          import_onnx_path="dddd_189_1.0_25_13000_2025-12-29-19-31-15.onnx",
                          charsets_path="charsets.json")
    api.run(port=1120, debug=False, host='0.0.0.0')
