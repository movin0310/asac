import React, { useRef } from 'react'
import Keyboard from 'react-simple-keyboard'
import 'react-simple-keyboard/build/css/index.css'

const tamilLayout = {
  default: [
    '\u0BCC \u0BC8 \u0BCA \u0BC7 \u0BC6 \u0BCD \u0BB0 \u0BB2 \u0BB5',
    '\u0BAF \u0BB3 \u0BA9 \u0B9A \u0BB5 \u0BAA \u0BB9 \u0B95',
    '\u0BA3 \u0BAE \u0BA4 \u0BA8 \u0B99 \u0B9F \u0BA4 \u0BC0',
    '{space} {bksp}'
  ]
}

export default function TamilKeyboard({ onKeyPress, inputName }) {
  const keyboard = useRef()

  const onChange = (input) => {
    onKeyPress(input)
  }

  return (
    <div className="mt-2 p-2 bg-gray-100 rounded-lg">
      <Keyboard
        keyboardRef={r => (keyboard.current = r)}
        layoutName="default"
        layout={tamilLayout}
        onChange={onChange}
        onKeyPress={button => {
          if (button === '{bksp}') {
            const currentInput = keyboard.current.getInput(inputName)
            onKeyPress(currentInput.slice(0, -1))
          }
        }}
        display={{
          '{bksp}': 'Delete ⌫',
          '{space}': 'Space ␣'
        }}
        theme="hg-theme-default hg-layout-default tamil-keyboard"
        buttonTheme={[
          {
            class: "hg-button-tamil",
            buttons: "\u0BCC \u0BC8 \u0BCA \u0BC7 \u0BC6 \u0BCD \u0BB0 \u0BB2 \u0BB5 \u0BAF \u0BB3 \u0BA9 \u0B9A \u0BB5 \u0BAA \u0BB9 \u0B95 \u0BA3 \u0BAE \u0BA4 \u0BA8 \u0B99 \u0B9F \u0BA4 \u0BC0"
          }
        ]}
      />
      <style>{`
        .tamil-keyboard .hg-button {
          font-family: 'Noto Sans Tamil', sans-serif;
          font-size: 1.2rem;
        }
      `}</style>
    </div>
  )
}
